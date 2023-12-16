HEADER = r"""
\documentclass{minimal}
\usepackage[paperwidth=297mm,paperheight=420mm,top=5mm,bottom=5mm,left=5mm,right=5mm]{geometry}
\usepackage{polyglossia}
\usepackage{fontspec}
\usepackage{xcolor}
\usepackage{tikz}
\setmainfont{Arial}
\begin{document}
\fontsize{11pt}{14pt}\selectfont
\setlength\parindent{0pt}
\tikzstyle{box}=[draw, dashed, rectangle, inner sep=8pt]
""".strip()

GREYTEXT = r"""{\fontsize{9pt}{11pt}\selectfont \textcolor{gray}{<GREYTEXT>}}"""

GREYTEXT_LANGS = {
    "by": "Да пытаньня {}",
    "en": "Handout for question {}",
    "kz": "{}-сұрақтың үлестіру материалы",
    "ru": "К вопросу {}",
    "sr": "Materijal za deljenje uz pitanje {}",
    "ua": "До запитання {}",
    "uz": "{} саволга тарқатма материал",
}

TIKZBOX_START = r"""{\centering
"""

TIKZBOX_INNER = r"""
\begin{tikzpicture}
\node[box, minimum width=<QWIDTH>\linewidth, text width=<QWIDTH>\linewidth-16pt, align=center] {<CONTENTS>};
\end{tikzpicture}
""".strip()

TIKZBOX_END = "\n}"

IMG = r"""\includegraphics<IMGWIDTH>{<IMGPATH>}"""

IMGWIDTH = r"[width=<QWIDTH>\textwidth]"
