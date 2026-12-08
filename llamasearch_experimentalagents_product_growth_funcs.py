"""مولّد تلقائياً — مكتبة llamasearch_experimentalagents_product_growth لـ APL.

مكتبة llamasearch_experimentalagents_product_growth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llamasearch_experimentalagents_product_growth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_FUNCS = {
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_اجينتس_اناليزير_اناليز_فيدباك": "llamasearch_experimentalagents_product_growth.agents.analyzer.analyze_feedback",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_اجينتس_ستراتيجيست_جينيرات_جروث_ستراتيجيس": "llamasearch_experimentalagents_product_growth.agents.strategist.generate_growth_strategies",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_اناليز_نص": "llamasearch_experimentalagents_product_growth.core.llm.analyze_text",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_تشات_كومبليتيون": "llamasearch_experimentalagents_product_growth.core.llm.chat_completion",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_جينيرات_ستراتيجيس": "llamasearch_experimentalagents_product_growth.core.llm.generate_strategies",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_LLM_بروفيدير": "llamasearch_experimentalagents_product_growth.core.llm_router.LLMProvider",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_LLM_راوتير": "llamasearch_experimentalagents_product_growth.core.llm_router.LLMRouter",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_LLM_راوتير_جلب_افيلابل_موديلس": "llamasearch_experimentalagents_product_growth.core.llm_router.LLMRouter.get_available_models",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_LLM_راوتير_سيليكت_موديل": "llamasearch_experimentalagents_product_growth.core.llm_router.LLMRouter.select_model",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_LLM_موديل": "llamasearch_experimentalagents_product_growth.core.llm_router.LLMModel",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_LLM_موديل_إلى_قاموس": "llamasearch_experimentalagents_product_growth.core.llm_router.LLMModel.to_dict",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_جلب_افيلابل_موديلس": "llamasearch_experimentalagents_product_growth.core.llm_router.get_available_models",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_جلب_موديل_فور_تاسك": "llamasearch_experimentalagents_product_growth.core.llm_router.get_model_for_task",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ريسبونس": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMResponse",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ريسبونس_إلى_قاموس": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMResponse.to_dict",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_فونكتيون": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMFunction",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_فونكتيون_إلى_قاموس": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMFunction.to_dict",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_كلينت": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMClient",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_كلينت_كومبليت": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMClient.complete",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج_إلى_قاموس": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage.to_dict",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج_اسيستانت": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage.assistant",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج_سيستيم": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage.system",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج_فونكتيون": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage.function",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج_وسير": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage.user",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_إنشاء_كلينت": "llamasearch_experimentalagents_product_growth.core.llm_client.create_client",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_افتح_AI_كلينت": "llamasearch_experimentalagents_product_growth.core.llm_client.OpenAIClient",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_افتح_AI_كلينت_كومبليت": "llamasearch_experimentalagents_product_growth.core.llm_client.OpenAIClient.complete",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_انثروبيك_كلينت": "llamasearch_experimentalagents_product_growth.core.llm_client.AnthropicClient",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_انثروبيك_كلينت_كومبليت": "llamasearch_experimentalagents_product_growth.core.llm_client.AnthropicClient.complete",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_لوكال_موديل_كلينت": "llamasearch_experimentalagents_product_growth.core.llm_client.LocalModelClient",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_لوكال_موديل_كلينت_كومبليت": "llamasearch_experimentalagents_product_growth.core.llm_client.LocalModelClient.complete",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كومبليت_برومبت": "llamasearch_experimentalagents_product_growth.core.llm.complete_prompt",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_بريوريتي": "llamasearch_experimentalagents_product_growth.models.strategy.Priority",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_جروث_ريكومينداتيون": "llamasearch_experimentalagents_product_growth.models.strategy.GrowthRecommendation",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_جروث_ريكومينداتيون_إلى_قاموس": "llamasearch_experimentalagents_product_growth.models.strategy.GrowthRecommendation.to_dict",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_جروث_ريكومينداتيون_فاليدات_جتم_ستراتيجيس": "llamasearch_experimentalagents_product_growth.models.strategy.GrowthRecommendation.validate_gtm_strategies",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_ستراتيجيك_رودماب": "llamasearch_experimentalagents_product_growth.models.strategy.StrategicRoadmap",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_ستراتيجيك_رودماب_إلى_قاموس": "llamasearch_experimentalagents_product_growth.models.strategy.StrategicRoadmap.to_dict",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_اناليسيس_ريسولتس": "llamasearch_experimentalagents_product_growth.models.feedback.AnalysisResults",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_اناليسيس_ريسولتس_إلى_كلوستيرس": "llamasearch_experimentalagents_product_growth.models.feedback.AnalysisResults.to_clusters",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_فيدباك_ساورك": "llamasearch_experimentalagents_product_growth.models.feedback.FeedbackSource",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_كلوستير": "llamasearch_experimentalagents_product_growth.models.feedback.Cluster",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_كوستومير_فيدباك": "llamasearch_experimentalagents_product_growth.models.feedback.CustomerFeedback",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_كوستومير_فيدباك_ضبط_يد_يف_لاشيء": "llamasearch_experimentalagents_product_growth.models.feedback.CustomerFeedback.set_id_if_none",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_وسير_نوع": "llamasearch_experimentalagents_product_growth.models.feedback.UserType",
}

LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_CONSTS = {
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_LLM_بروفيدير_LOCAL": "llamasearch_experimentalagents_product_growth.core.llm_router.LLMProvider.LOCAL",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_LLM_بروفيدير_انثروبيك": "llamasearch_experimentalagents_product_growth.core.llm_router.LLMProvider.ANTHROPIC",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_راوتير_LLM_بروفيدير_وبيني": "llamasearch_experimentalagents_product_growth.core.llm_router.LLMProvider.OPENAI",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج_ROLE_USER": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage.ROLE_USER",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج_ROLE_اسيستانت": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage.ROLE_ASSISTANT",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج_ROLE_سيستيم": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage.ROLE_SYSTEM",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_كور_لم_كلينت_LLM_ميساج_ROLE_فونكتيون": "llamasearch_experimentalagents_product_growth.core.llm_client.LLMMessage.ROLE_FUNCTION",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_LAND_AND_يكسباند": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.LAND_AND_EXPAND",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_VALUE_BASED_بريسينج": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.VALUE_BASED_PRICING",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_VIRAL_LOOPS": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.VIRAL_LOOPS",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_اكاونت_BASED_ماركيتينج": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.ACCOUNT_BASED_MARKETING",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_ضرب_LED_جروث": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.PRODUCT_LED_GROWTH",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_فريميوم": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.FREEMIUM",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_كوستومير_ادفوكاسي": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.CUSTOMER_ADVOCACY",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_كومونيتي_بويلدينج": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.COMMUNITY_BUILDING",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_كونتينت_ماركيتينج": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.CONTENT_MARKETING",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_GTM_ستراتيجي_يكوسيستيم_بارتنيرشيبس": "llamasearch_experimentalagents_product_growth.models.strategy.GTMStrategy.ECOSYSTEM_PARTNERSHIPS",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_بريوريتي_HIGH": "llamasearch_experimentalagents_product_growth.models.strategy.Priority.HIGH",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_بريوريتي_LOW": "llamasearch_experimentalagents_product_growth.models.strategy.Priority.LOW",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_ستراتيجي_بريوريتي_ميديوم": "llamasearch_experimentalagents_product_growth.models.strategy.Priority.MEDIUM",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_فيدباك_ساورك_APP": "llamasearch_experimentalagents_product_growth.models.feedback.FeedbackSource.APP",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_فيدباك_ساورك_EMAIL": "llamasearch_experimentalagents_product_growth.models.feedback.FeedbackSource.EMAIL",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_فيدباك_ساورك_OTHER": "llamasearch_experimentalagents_product_growth.models.feedback.FeedbackSource.OTHER",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_فيدباك_ساورك_سوبورت": "llamasearch_experimentalagents_product_growth.models.feedback.FeedbackSource.SUPPORT",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_فيدباك_ساورك_سورفي": "llamasearch_experimentalagents_product_growth.models.feedback.FeedbackSource.SURVEY",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_فيدباك_ساورك_سوسيال": "llamasearch_experimentalagents_product_growth.models.feedback.FeedbackSource.SOCIAL",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_فيدباك_ساورك_ينتيرفيو": "llamasearch_experimentalagents_product_growth.models.feedback.FeedbackSource.INTERVIEW",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_وسير_نوع_FREE": "llamasearch_experimentalagents_product_growth.models.feedback.UserType.FREE",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_وسير_نوع_NEW": "llamasearch_experimentalagents_product_growth.models.feedback.UserType.NEW",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_وسير_نوع_PAID": "llamasearch_experimentalagents_product_growth.models.feedback.UserType.PAID",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_وسير_نوع_تشورنيد": "llamasearch_experimentalagents_product_growth.models.feedback.UserType.CHURNED",
    "لاماسيرتش_يكسبيريمينتالاجينتس_ضرب_جروث_موديلس_فيدباك_وسير_نوع_ونكنون": "llamasearch_experimentalagents_product_growth.models.feedback.UserType.UNKNOWN",
}

IMPORT_MODULES = ['llamasearch_experimentalagents_product_growth', 'llamasearch_experimentalagents_product_growth.agents.analyzer', 'llamasearch_experimentalagents_product_growth.agents.strategist', 'llamasearch_experimentalagents_product_growth.core.llm', 'llamasearch_experimentalagents_product_growth.core.llm_client', 'llamasearch_experimentalagents_product_growth.core.llm_router', 'llamasearch_experimentalagents_product_growth.models.feedback', 'llamasearch_experimentalagents_product_growth.models.strategy']
IMPORT_CHECK = r"(?<![\w.])(?:llamasearch_experimentalagents_product_growth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_HELP = [
    "# llamasearch_experimentalagents_product_growth - مكتبة llamasearch_experimentalagents_product_growth للغة APL",
]

_LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llamasearch_experimentalagents_product_growth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_CONSTS:
        return LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_CONSTS[word]
    if word in LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_FUNCS:
        return LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLAMASEARCH_EXPERIMENTALAGENTS_PRODUCT_GROWTH_TOKEN.sub(_llamasearch_experimentalagents_product_growth_replace, text)
