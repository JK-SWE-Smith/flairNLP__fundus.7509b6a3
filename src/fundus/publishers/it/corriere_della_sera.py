import re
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


class CorriereDellaSeraParser(ParserProxy):


    class V1(BaseParser):
        _summary_selector = XPath("//p[contains(@class, 'summary')]")
        _paragraph_selector = XPath(
            "//p[@class='chapter-paragraph' and text()]")
        _subheadline_selector = XPath(
            "//h2[contains(@class, 'native-summary-content')]")
        _title_selector = XPath("//h1[contains(@class, 'title')]")

        @attribute
        def title(self) ->Optional[str]:
            """Extract the article title"""
            title_element = self._title_selector(self._html)
            if title_element:
                return title_element[0].text_content().strip()
            return None

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """Extract the article body"""
            return extract_article_body_with_selector(
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector,
                summary_selector=self._summary_selector
            )

        @attribute
        def authors(self) ->List[str]:
            """Extract the authors"""
            return generic_author_parsing()

        @attribute
        def publishing_date(self) ->Optional[datetime]:
            """Extract the publishing date"""
            return generic_date_parsing()

        @attribute
        def topics(self) ->List[str]:
            """Extract the topics"""
            return generic_topic_parsing()

        @attribute
        def images(self) ->List[Image]:
            """Extract the images"""
            return image_extraction()
