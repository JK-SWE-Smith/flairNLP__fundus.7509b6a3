import datetime
import re
from typing import List, Optional

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    image_extraction,
)


class DizindabaParser(ParserProxy):


    class V1(BaseParser):
        _author_selector = '(?i)(intatheli|by):(?P<author>[A-z\\s]*)\\|'
        _compiled_author_selector = re.compile(_author_selector)
        _paragraph_selector = XPath(
            f"//div[@itemprop='articleBody']/p[not(re:test(string(),'{_author_selector}')) and text()]"
            , namespaces={'re': 'http://exslt.org/regular-expressions'})
        _subheadline_selector = XPath(
            "//div[@itemprop='articleBody']/p[not(position()>1 or text())]/strong"
            )

        @attribute
        def body(self) -> Optional[ArticleBody]:
            return extract_article_body_with_selector(self._paragraph_selector, self._subheadline_selector)

        @attribute
        def authors(self) -> List[str]:
            return generic_author_parsing(self._compiled_author_selector)

        @attribute
        def publishing_date(self) -> Optional[datetime.datetime]:
            return None

        @attribute
        def title(self) -> Optional[str]:
            return None

        @attribute
        def images(self) -> List[Image]:
            return []
