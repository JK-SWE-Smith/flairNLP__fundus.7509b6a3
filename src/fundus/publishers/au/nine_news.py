import datetime
from typing import List, Optional

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    image_extraction,
)


import datetime
from typing import List, Optional

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    image_extraction,
)


class NineNewsParser(ParserProxy):


    class V1(BaseParser):
        _bloat_regex = '^READ MORE:'
        _paragraph_selector = XPath(
            f"//div[@class='article__body'] //div[@class='block-content'] /div[child::span and not(re:test(string(), '{_bloat_regex}'))]"
            , namespaces={'re': 'http://exslt.org/regular-expressions'})
        _subheadline_selector = XPath(
            "//div[@class='article__body'] //div[@class='block-content'] /div[child::h3]"
            )

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self.html,
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector
            )

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self.html)

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            # Extract title from h1 tag in the article
            title_element = self.html.xpath("//div[@class='article__header']//h1")
            if title_element:
                return title_element[0].text_content().strip()
            # Fallback to any h1 on the page
            title_element = self.html.xpath("//h1")
            if title_element:
                return title_element[0].text_content().strip()
            return None

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self.html)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self.html)
