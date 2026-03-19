from datetime import datetime
from typing import List, Optional

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_topic_parsing,
    image_extraction,
)


class HeiseParser(ParserProxy):


    class V1(BaseParser):
        _summary_selector = XPath(
            "//article[not(@data-component='TeaserContainer')]//p[@class='a-article-header__lead'] | //article[not(@data-component='TeaserContainer')]//div[@id='lead']/p"
            )
        _subheadline_selector = XPath(
            "//article[not(@data-component='TeaserContainer')]//h3[contains(@class,'subheading')] | //article[not(@data-component='TeaserContainer')]//h2[@class='heading-h2 replaced-h1']"
            )
        _paragraph_selector = XPath(
            "//div[contains(class, article-content)]/p[not(@class or ((string-length(text()) < 3) and (contains(text(), '(') or contains(span, '('))) or contains(text(), '=== Anzeige / Sponsorenhinweis') or contains(text(), 'Tipp: Wir sind bei WhatsApp!') or contains(a, 'heise+ abonnieren') or contains(text(), '► ')) or @class='antwort rte__abs--antwort' or @class='frage rte__abs--frage' or @class='json-ld-paid-content-marker']  | //div[contains(class, article-content)]//ul[@class='rte__list rte__list--unordered' or @class='boxtext']/li | //div[@class='ringCommonDetail ringBlockType-paragraph ']/p | //div[@class='ringCommonDetail ringBlockType-paragraph ']//ul/li"
            )

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self,
                summary_selector=self._summary_selector,
                subheadline_selector=self._subheadline_selector,
                paragraph_selector=self._paragraph_selector,
            )

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self)

        @attribute
        def publishing_date(self) ->Optional[datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self)

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self, element="h1")

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self)
