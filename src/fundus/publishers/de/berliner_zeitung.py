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


class BerlinerZeitungParser(ParserProxy):

    class V1(BaseParser):
        _paragraph_selector = CSSSelector('div[id=articleBody] > p')
        _summary_selector = CSSSelector('div[data-testid=article-header] > p')
        _subheadline_selector = CSSSelector('div[id=articleBody] > h2')
        _title_selector = CSSSelector('h1')
        _meta_title_selector = CSSSelector('meta[property="og:title"]')

        @attribute
        def body(self) -> Optional[ArticleBody]:
            return extract_article_body_with_selector(
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector,
                summary_selector=self._summary_selector
            )

        @attribute
        def title(self) -> Optional[str]:
            # Try to find title in h1 tag
            elements = self._title_selector(self.response)
            if elements:
                return elements[0].text_content().strip()
            
            # Try meta tag for og:title
            elements = self._meta_title_selector(self.response)
            if elements:
                return elements[0].get('content', '').strip()
            
            return None

        @attribute
        def authors(self) -> List[str]:
            return generic_author_parsing(self.response)

        @attribute
        def publishing_date(self) -> Optional[datetime.datetime]:
            return generic_date_parsing(self.response)

        @attribute
        def topics(self) -> List[str]:
            return generic_topic_parsing(self.response)

        @attribute
        def images(self) -> List[Image]:
            return image_extraction(self.response)
