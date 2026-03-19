import re
from datetime import datetime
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


class LaRepubblicaParser(ParserProxy):
    class V1(BaseParser):
        _summary_selector = CSSSelector('div.story__summary p')
        _paragraph_selector = CSSSelector('div.story__text p')
        _subheadline_selector = CSSSelector('div.story__text h2')

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            selector = CSSSelector('h1')
            matched = selector(self.html)
            if matched:
                return matched[0].text_content()
            return None

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self.html,
                summary_selector=self._summary_selector,
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector,
            )

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self.html)

        @attribute
        def publishing_date(self) ->Optional[datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self.html)

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self.html)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self.html)
