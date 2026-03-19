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


class JungeWeltParser(ParserProxy):


    class V1(BaseParser):
        _paragraph_selector = XPath(
            "//div[@class = 'row']/div[contains(@class, 'col') and not(@class = 'col-md-8 mx-auto mt-4 bg-light')]/p"
            )
        _summary_selector = CSSSelector('.teaser.lead')
        _subheadline_selector = XPath(
            "//div[@class = 'row']/div[contains(@class,'col')]/h3")
        _free_access_selector = XPath(
            "//h1[text()='Sie sind nun eingeloggt.']|//p[@class='m-1']")

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self.html,
                paragraph_selector=self._paragraph_selector,
                summary_selector=self._summary_selector,
                subheadline_selector=self._subheadline_selector
            )

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self.html)

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            title_selector = XPath("//h1")
            title_element = title_selector(self.html)
            if title_element:
                return title_element[0].text_content()
            return None

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self.html)

        @attribute
        def free_access(self) ->bool:
            """TODO: Implement this function"""
            return bool(self._free_access_selector(self.html))

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self.html)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self.html)
