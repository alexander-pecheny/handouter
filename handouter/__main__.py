#!/usr/bin/env python
# -*- coding: utf-8 -*-
import argparse
import os
import subprocess
import sys

from handouter.tex_internals import (
    GREYTEXT,
    GREYTEXT_LANGS,
    HEADER,
    IMG,
    IMGWIDTH,
    TIKZBOX_END,
    TIKZBOX_INNER,
    TIKZBOX_START,
)


def read_file(filepath):
    with open(filepath, "r", encoding="utf8") as f:
        contents = f.read()
    return contents


def write_file(filepath, contents):
    with open(filepath, "w", encoding="utf8") as f:
        f.write(contents)


class HandoutGenerator:
    RESERVED_WORDS = ["image", "for_question", "columns", "rows", "resize_image"]

    def __init__(self, args):
        self.args = args
        self.blocks = [HEADER]

    def wrap_val(self, key, val):
        if key in ("columns", "rows"):
            return int(val.strip())
        if key in ("resize_image",):
            return float(val.strip())
        return val.strip()

    def parse_input(self, filepath):
        contents = read_file(filepath)
        blocks = contents.split("\n---\n")
        result = []
        for block_ in blocks:
            block = block_.strip()
            block_dict = {}
            text = []
            lines = block.split("\n")
            for line in lines:
                sp = line.split(":", 1)
                if sp[0] in self.RESERVED_WORDS:
                    block_dict[sp[0]] = self.wrap_val(sp[0], sp[1])
                else:
                    text.append(line.strip())
            if text:
                block_dict["text"] = "\n".join(text)
            result.append(block_dict)
        return result

    def generate_for_question(self, question_num):
        return GREYTEXT.replace(
            "<GREYTEXT>", GREYTEXT_LANGS[self.args.lang].format(question_num)
        )

    def make_tikzbox(self, contents, qwidth, textwidth):
        return TIKZBOX_INNER.replace("<CONTENTS>", contents).replace(
            "<QWIDTH>", str(qwidth)
        ).replace(
            "<TEXTWIDTH>", textwidth
        )

    def generate_regular_block(self, block):
        if bool(block.get("image")) == bool(block.get("text")):
            print(
                f"error in block {block}: exactly one of (image, text) should be present",
                file=sys.stderr,
            )
            sys.exit(1)
        qwidth = round(0.96 / block["columns"], 2)
        rows = []
        if block.get("image"):
            img_qwidth = block.get("resize_image") or 1.0
            imgwidth = IMGWIDTH.replace("<QWIDTH>", str(img_qwidth))
            contents = IMG.replace("<IMGPATH>", block["image"]).replace(
                "<IMGWIDTH>", imgwidth
            )
        else:
            contents = block["text"]
        textwidth = ", text width=<QWIDTH>\linewidth-16pt".replace("<QWIDTH>", str(qwidth))
        for _ in range(block.get("rows") or 1):
            row = (
                TIKZBOX_START
                + "\n".join([self.make_tikzbox(contents, qwidth, textwidth)] * block["columns"])
                + TIKZBOX_END
            )
            rows.append(row)
        return "\n\n\\vspace{1mm}\n\n".join(rows)

    def generate(self):
        for block in self.parse_input(self.args.filename):
            if self.args.debug:
                print(block)
            if block.get("for_question"):
                self.blocks.append(self.generate_for_question(block["for_question"]))
            elif block["columns"]:
                self.blocks.append(self.generate_regular_block(block))
        self.blocks.append("\\end{document}")
        return "\n\n".join(self.blocks)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("filename", help="file with description")
    parser.add_argument("--lang", default="ru")
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()

    tex_contents = HandoutGenerator(args).generate()
    file_dir = os.path.dirname(os.path.abspath(args.filename))

    tex_path = os.path.join(file_dir, f"handouts_{args.lang}.tex")
    write_file(tex_path, tex_contents)

    subprocess.run(["tectonic", os.path.basename(tex_path)], check=True, cwd=file_dir)

    print(f"Output file: {tex_path[:-4]}.pdf")

    if not args.debug:
        os.remove(tex_path)


if __name__ == "__main__":
    main()
