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


class RuhrNachrichtenParser(ParserProxy):


    class V1(BaseParser):
        _summary_selector = CSSSelector(
            'div.article__content > p.article__teaser-text')
        _paragraph_selector = CSSSelector(
            'div.article__content > p:not([class])')
        _subheadline_selector = CSSSelector('div.article__content > h2')
        _title_selector = CSSSelector('h1.article__title')
        _author_selector = CSSSelector('span.article__author a, p.article__author')
        _topic_selector = CSSSelector('meta[name="keywords"]')

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self,
                summary_selector=self._summary_selector,
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector,
            )

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self)

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self, author_selector=self._author_selector)

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            return generic_date_parsing(self._get_html_root(), selector=self._title_selector)

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self, topic_selector=self._topic_selector)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self)
