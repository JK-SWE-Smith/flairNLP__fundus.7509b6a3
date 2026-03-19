import datetime
import re
from typing import List, Optional

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, ParserProxy, attribute
from fundus.parser.data import Image
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    image_extraction,
)


class JyllandsPostenParser(ParserProxy):


    class V1(BaseParser):
        _paragraph_selector = XPath(
            "//section/article/div[contains(@class, 'c-article-inline')]/div[contains(@class, 'c-article-inline')]/div[contains(@class, 'c-article-inline')]/div/div/p | //article/p[contains(@class, '-text') and text()]"
            )
        _summary_selector = XPath('//header/p')
        _subheadline_selector = XPath(
            "//section/article/div[contains(@class, 'c-article-inline')]/div[contains(@class, 'c-article-inline')]/div[contains(@class, 'c-article-inline')]/div/div/h3 | //article/h3"
            )
        _headline_selector = XPath('//h1/text()')

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self.prepared_html,
                paragraph_selector=self._paragraph_selector,
                summary_selector=self._summary_selector,
                subheadline_selector=self._subheadline_selector
            )

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            return self._headline_selector(self.prepared_html)

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self.prepared_html)

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self.prepared_html)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self.prepared_html)
