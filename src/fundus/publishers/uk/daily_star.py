import datetime
from typing import List, Optional

from lxml.cssselect import CSSSelector
from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_topic_parsing,
    image_extraction,
)


class DailyStarParser(ParserProxy):
    class V1(BaseParser):
        _summary_selector = CSSSelector('p.sub-title')
        _paragraph_selector = XPath("//div[@class='article-body'] /p[text()]")

        @attribute
        def body(self) ->Optional[ArticleBody]:
            return extract_article_body_with_selector(self._paragraph_selector)

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            return generic_date_parsing("time")

        @attribute
        def authors(self) ->List[str]:
            return generic_author_parsing(".author")

        @attribute
        def title(self) ->Optional[str]:
            return None

        @attribute
        def topics(self) ->List[str]:
            return generic_topic_parsing(".breadcrumb")

        @attribute
        def images(self) ->List[Image]:
            return image_extraction(self._paragraph_selector)
