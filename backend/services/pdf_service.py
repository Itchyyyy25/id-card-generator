from playwright.async_api import async_playwright

async def generate_pdf(html_content: str, width_mm: float, height_mm: float) -> bytes:
    """
    Takes a complete HTML string, renders it in headless Chromium,
    and returns a PDF binary at exact physical CR80 dimensions.
    Never writes to disk — streams directly to caller.
    """
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        # Load the HTML content directly — no file needed
        await page.set_content(html_content, wait_until="networkidle")
        
        # Wait for fonts to be ready
        await page.evaluate("document.fonts.ready")
        
        # Generate PDF at exact physical dimensions
        pdf_binary = await page.pdf(
            width=f"{width_mm}mm",
            height=f"{height_mm}mm",
            print_background=True,
            margin={
                "top": "0mm",
                "right": "0mm", 
                "bottom": "0mm",
                "left": "0mm"
            }
        )
        
        await browser.close()
        return pdf_binary