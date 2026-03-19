import datetime
from typing import List, Optional

from lxml.cssselect import CSSSelector
from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, ParserProxy, attribute
from fundus.parser.data import Image
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_topic_parsing,
    image_extraction,
)


class NettavisenParser(ParserProxy):
    class V1(BaseParser):
        _bloat_pattern: str = 'Les også:'
        _summary_selector = CSSSelector('p.lead-text')
        _subheadline_selector = CSSSelector('div.article-body > h2')
        _paragraph_selector = XPath(
            f"//div[contains(@class,'article-body')] /p[not(re:test(string(), '{_bloat_pattern}'))]"
            , namespaces={'re': 'http://exslt.org/regular-expressions'})
        _title_selector = CSSSelector('h1')

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self._paragraph_selector,
                summary_selector=self._summary_selector,
                subheadline_selector=self._subheadline_selector
            )

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            title_element = self._title_selector(self._html)
            if title_element:
                return title_element[0].text_content()
            return None

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self._html)

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self._html)

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self._html)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self._html)
