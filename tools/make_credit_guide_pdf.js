// Makes docs/credit-guide.pdf from tools/credit-guide-print.html (written by python3 tools/build.py).
// Run: node tools/make_credit_guide_pdf.js
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(__dirname, 'credit-guide-print.html'));
  await page.pdf({
    path: path.join(__dirname, '..', 'docs', 'credit-guide.pdf'),
    format: 'A4',
    printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#666;">Home Loan Essentials Credit Guide · Page <span class="pageNumber"></span> of <span class="totalPages"></span></div>',
    margin: { top: '18mm', bottom: '20mm', left: '18mm', right: '18mm' },
  });
  await browser.close();
  console.log('wrote docs/credit-guide.pdf');
})();
