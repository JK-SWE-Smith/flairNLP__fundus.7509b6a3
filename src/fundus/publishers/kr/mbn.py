import re
from datetime import datetime
from typing import List, Optional

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_nodes_to_text,
    image_extraction,
    transform_breaks_to_tag,
)


class MBNParser(ParserProxy):
    class V1(BaseParser):
        _paragraph_bloat_regex = r"^\[.*\]$"

        _paragraph_selector = XPath(
            f"//div[@itemprop='articleBody']//p[(normalize-space() or @class='br-wrap') and not(re:test(string(), '{_paragraph_bloat_regex}') or @class='summary_line') and text()]",
            namespaces={"re": "http://exslt.org/regular-expressions"},
        )
        _subheadline_selector = XPath(
            "//div[@itemprop='articleBody']//p[@class='br-wrap' and not(text())]//*[self::b or (self::span and contains(@style, 'bold'))]"
        )
        _summary_selector = XPath("//div[contains(@class,'midtitle_text')]| //p[@class='summary_line']")

        _full_text_selector = XPath("//div[@itemprop='articleBody']")

        _article_author_selector = XPath("//li[@class='author']")

        @attribute
        def body(self) -> Optional[ArticleBody]:
            doc = None
            nodes = self._full_text_selector(self.precomputed.doc)
            if nodes and len(nodes) == 1:
                element = nodes[0]
                if element.xpath(".//p[normalize-space()]"):
                    for ad in element.xpath(".//div[contains(@class,'ad_wrap')]"):
                        parent = ad.getparent()
                        if parent is not None:
                            parent.remove(ad)
                if element.xpath("./self::div[@class='article_body']"):
                    # In case this uses the economy section layout, we need to transform <br> tags to paragraphs
                    transform_breaks_to_tag(element)
                else:
                    transform_breaks_to_tag(element, __class__="summary_line")
            return extract_article_body_with_selector(
                doc=doc if doc is not None else self.precomputed.doc,
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector,
                summary_selector=self._summary_selector,
            )

        @attribute
        def authors(self) -> List[str]:
            if not (
                author_string := generic_author_parsing(
                    self.precomputed.ld.xpath_search("NewsArticle//author", scalar=False)
                )
            ):
                authors = generic_author_parsing(
                    generic_nodes_to_text(self._article_author_selector(self.precomputed.doc))
                )
                return [re.sub(r"\s*기자\s*", "", author) for author in authors]
            return generic_author_parsing(author_string)

        @attribute
        def publishing_date(self) -> Optional[datetime]:
            return generic_date_parsing(
                self.precomputed.ld.xpath_search("NewsArticle//datePublished", scalar=True)
                or self.precomputed.meta.get("article:published_time")
            )
