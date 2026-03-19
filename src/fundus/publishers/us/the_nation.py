import re
from datetime import date, datetime
from typing import List, Optional

import lxml.html
from lxml.cssselect import CSSSelector
from lxml.etree import XPath

from fundus.parser import (
    ArticleBody,
    BaseParser,
    Image,
    ParserProxy,
    attribute,
    function,
)
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_topic_parsing,
    image_extraction,
)


class TheNationParser(ParserProxy):
    class V1(BaseParser):
        VALID_UNTIL = date(2023, 7, 22)
        _summary_selector: XPath = CSSSelector('.article-header-content > h2')
        _paragraph_selector: XPath = CSSSelector('.article-body-inner > p')
        _aside_selector = CSSSelector('aside')
        _html_fix_pattern = re.compile(
            'name="sft_double_opt_sail"\\s*value="yes"\\s/>\\s*</form>')

        @function(priority=1)
        def _fix_malformed_html(self) -> None:
            """Fix malformed HTML by removing the double opt-in form."""
            html_str = lxml.html.tostring(self.precomputed.doc, encoding='unicode')
            fixed_html = self._html_fix_pattern.sub('', html_str)
            self.precomputed.doc = lxml.html.fromstring(fixed_html)

        @function(priority=3)
        def _remove_aside(self) -> None:
            """Remove aside elements from the document."""
            for aside in self._aside_selector(self.precomputed.doc):
                aside.getparent().remove(aside)

        @attribute
        def body(self) -> Optional[ArticleBody]:
            return extract_article_body_with_selector(
                self.precomputed.doc, self._summary_selector, self._paragraph_selector
            )

        @attribute
        def authors(self) -> List[str]:
            return generic_author_parsing(self.precomputed.doc)

        @attribute
        def publishing_date(self) -> Optional[datetime]:
            return generic_date_parsing(self.precomputed.doc)

        @attribute
        def title(self) -> Optional[str]:
            # Try h1 with title class first
            title_elem = self.precomputed.doc.xpath("//h1[contains(@class, 'title')]")
            if title_elem:
                return title_elem[0].text_content().strip()
            # Fallback to title tag
            title_elem = self.precomputed.doc.xpath("//title")
            if title_elem:
                return title_elem[0].text_content().strip()
            return None

        @attribute
        def topics(self) -> List[str]:
            return generic_topic_parsing(self.precomputed.meta.get("keywords"))

        @attribute(priority=2)
        def images(self) -> List[Image]:
            return image_extraction(
                doc=self.precomputed.doc,
                paragraph_selector=self._paragraph_selector,
                upper_boundary_selector=XPath("//h1[contains(@class,'title')]"),
                caption_selector=XPath("./ancestor::figure//figcaption/text()|./ancestor::figure//figcaption/p"),
            )

    class V2(V1):
        # oh boy, TheNation is really a mess. they changed the layout 2023|7|22 but somehow the old articles still
        # use the old layout for main content, so we concatenate XPath from V1 onto V1_1.

        _summary_selector = XPath(
            "//div[@class='article-header-content'] /h2 | //article//div[contains(@class, 'article-title')] /p"
        )
        _paragraph_selector = XPath("(//article | //div[@class='article-body-inner']) / p")

        # remove aside function from V1
        def _remove_aside(self):
            pass

        @attribute
        def topics(self) -> List[str]:
            if topics := generic_topic_parsing(self.precomputed.meta.get("keywords")):
                return topics
            else:
                return generic_topic_parsing(self.precomputed.meta.get("sailthru.tags"))

        @attribute
        def images(self) -> List[Image]:
            return image_extraction(
                doc=self.precomputed.doc,
                paragraph_selector=self._paragraph_selector,
                upper_boundary_selector=XPath("//h1[contains(@class,'title')]"),
                caption_selector=XPath("./ancestor::figure//figcaption/text()|./ancestor::figure//figcaption/p"),
            )
