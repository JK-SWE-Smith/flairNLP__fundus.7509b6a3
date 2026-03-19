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


class VogueDEParser(ParserProxy):
    class V1(BaseParser):
        _paragraph_selector = XPath(
            "//div[@class='body__inner-container'] /p[text()]")
        _subheadline_selector = CSSSelector('div.body__inner-container > h2')
        _summary_selector = XPath("//div[contains(@class, 'ContentHeaderDek')]")

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector
            )

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self)

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self)

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            title_xpath = XPath("//h1 | //title")
            element = title_xpath(self._html)
            if element:
                return element[0].text_content().strip()
            return None

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self)
