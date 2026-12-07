"""مولّد تلقائياً — مكتبة rax لـ APL.

مكتبة rax: مقاييس ترتيب ودوال خسارة للتعلم الترتيبي (NDCG، MRR، AP، خسائر زوجية) بأسماء عربية..

الأسماء مأخوذة من سطح الحزمة العام rax: كل اسم عام بيترجم لمسار Python كامل
وبيشير لكائن حقيقي في الحزمة، حتى لو كان معرّف في موديول داخلي.
"""

import re

RAX_FUNCS = {
    "راكس_اب_متري": "rax.ap_metric",
    "راكس_ابروكس_ت_12_ن": "rax.approx_t12n",
    "راكس_باوند_ت_12_ن": "rax.bound_t12n",
    "راكس_دكج_2_لامبداويغت": "rax.dcg2_lambdaweight",
    "راكس_دكج_لامبداويغت": "rax.dcg_lambdaweight",
    "راكس_دكج_متري": "rax.dcg_metric",
    "راكس_جومبيل_ت_12_ن": "rax.gumbel_t12n",
    "راكس_لابيلديف_لامبداويغت": "rax.labeldiff_lambdaweight",
    "راكس_ليستمل_لوس": "rax.listmle_loss",
    "راكس_مر_متري": "rax.mrr_metric",
    "راكس_ندكج_متري": "rax.ndcg_metric",
    "راكس_وبا_متري": "rax.opa_metric",
    "راكس_بيرويس_هينج_لوس": "rax.pairwise_hinge_loss",
    "راكس_بيرويس_لوجيستيك_لوس": "rax.pairwise_logistic_loss",
    "راكس_بيرويس_مس_لوس": "rax.pairwise_mse_loss",
    "راكس_بيرويس_قر_لوس": "rax.pairwise_qr_loss",
    "راكس_بيرويس_سوفت_زيرو_واحد_لوس": "rax.pairwise_soft_zero_one_loss",
    "راكس_بوينتويس_مس_لوس": "rax.pointwise_mse_loss",
    "راكس_بوينتويس_سيجمويد_لوس": "rax.pointwise_sigmoid_loss",
    "راكس_بولي_1_سوفتماكس_لوس": "rax.poly1_softmax_loss",
    "راكس_بريسيسيون_متري": "rax.precision_metric",
    "راكس_ريكال_متري": "rax.recall_metric",
    "راكس_سيجمينت_ت_12_ن": "rax.segment_t12n",
    "راكس_سوفتماكس_لوس": "rax.softmax_loss",
    "راكس_فريد_سوفتماكس_لوس": "rax.unique_softmax_loss",
}

RAX_CONSTS = {
}

IMPORT_MODULES = ['rax']
IMPORT_CHECK = r"(?<![\w.])(?:rax)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAX_HELP = [
    "# rax - مكتبة rax: مقاييس ترتيب ودوال خسارة للتعلم الترتيبي (NDCG، MRR، AP، خسائر زوجية) بأسماء عربية.",
]

_RAX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rax_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAX_CONSTS:
        return RAX_CONSTS[word]
    if word in RAX_FUNCS:
        return RAX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAX_TOKEN.sub(_rax_replace, text)
