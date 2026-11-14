import { useEffect } from "react";
import { getSeoPage } from "./api";

// Uses the approved search text for a page, if one exists. Call it after useDocumentTitle on the page.
export function useSeoMeta(slug) {
  useEffect(() => {
    if (!slug) return undefined;
    let active = true;
    getSeoPage(slug)
      .then((page) => {
        if (!active) return;
        if (page.meta_title) document.title = page.meta_title;
        if (page.meta_description) {
          let m = document.querySelector('meta[name="description"]');
          if (!m) {
            m = document.createElement("meta");
            m.name = "description";
            document.head.appendChild(m);
          }
          m.content = page.meta_description;
        }
      })
      .catch(() => {});
    return () => {
      active = false;
    };
  }, [slug]);
}
