"""Credit Guide text. Used for /credit-guide.html and the downloadable /docs/credit-guide.pdf.

Items marked CONFIRM in the comments below must be checked and approved by the licensee (Purple Circle
Financial Services, and Home Loan Essentials Pty Ltd for its own licence) before this guide is relied on.
After any change here run:  python3 tools/build.py  and then  node tools/make_credit_guide_pdf.js
"""

UPDATED = "December 2026"

INTRO = ("This Credit Guide tells you who we are, how we are paid, what we must do before we help you with a loan, "
         "and what to do if you have a complaint. Please read it before you decide to use our services, and keep it for your records.")

SECTIONS = [
    ("Who we are", """
<p>Home Loan Essentials is a mortgage broking business serving clients on the Gold Coast, in Brisbane and across Australia.</p>
<p><strong>Your broker:</strong> Jack Perkins, Credit Representative number 560074.</p>
<p>Jack is an authorised credit representative of <strong>Purple Circle Financial Services Pty Ltd</strong> (ABN 21 611 305 170), which holds Australian Credit Licence 486112. Purple Circle is our licensee, and it is responsible for the credit assistance Jack provides under its licence.</p>
<p><strong>Home Loan Essentials Pty Ltd</strong> also holds its own Australian Credit Licence 389160, under which it arranges loans with Mortgage House and Mortgage Street.</p>
"""),
    ("Which licence applies to your loan", """
<p>Most loans we help with are arranged by Jack as a credit representative of Purple Circle (Australian Credit Licence 486112). Loans with Mortgage House or Mortgage Street are arranged under Home Loan Essentials Pty Ltd's own licence (Australian Credit Licence 389160). We will tell you which licence applies before we start work on your application.</p>
"""),
    ("Contact details", """
<ul>
  <li>Phone: <a href="tel:0478938981">0478 938 981</a></li>
  <li>Email: <a href="mailto:jack@homeloanessentials.com.au">jack@homeloanessentials.com.au</a></li>
  <li>Website: <a href="https://homeloanessentials.com.au">homeloanessentials.com.au</a></li>
  <li>Location: Gold Coast &amp; Brisbane, Australia</li>
</ul>
"""),
    ("What we do", """
<p>We help you find and apply for home loans, refinances, investment loans, construction loans and other credit. We have access to a panel of more than 30 banks, credit unions and non-bank lenders. We do not have access to every lender or every loan product in the market. You can ask us for a list of the lenders on our panel at any time.</p>
<!-- CONFIRM (licensee): if Purple Circle's approved Credit Guide lists the lenders we used most often in the last financial year, add that list here. -->
"""),
    ("Our obligations to you", """
<p>Before we recommend a loan, the law requires us to:</p>
<ul>
  <li>act in your best interests, and put your interests first where there is a conflict;</li>
  <li>make reasonable inquiries about your requirements and objectives, and about your financial situation;</li>
  <li>take reasonable steps to verify your financial situation; and</li>
  <li>make a preliminary assessment of whether the loan is not unsuitable for you.</li>
</ul>
<p>A loan will be unsuitable if it does not meet your requirements and objectives, or if you could only meet the repayments with substantial hardship. We will not suggest or help you apply for a loan we assess as unsuitable.</p>
<p>You can ask us for a copy of our preliminary assessment. If you ask within two years of the loan being settled, we will give it to you within 7 business days. If you ask later than that (up to seven years after settlement), we will give it to you within 21 business days. There is no charge.</p>
<p>Before we provide credit assistance, we will also give you a Credit Proposal Disclosure document. It explains the fees and commissions that apply to the loan we recommend.</p>
"""),
    ("Fees you pay us", """
<p>We do not charge you a fee for standard home loan broking services.</p>
<p>In some cases, such as specialist or commercial lending, a broker fee may apply. If it does, we will tell you the amount and when it is payable, in writing, before we do any work. You will not have to pay a fee you have not agreed to.</p>
<p>Lenders and other third parties may charge their own fees, such as application, valuation, settlement and government fees. We will tell you about the fees we know of before you apply.</p>
<!-- CONFIRM (licensee): broker fee policy, and whether any fee could be payable if a client withdraws after approval. -->
"""),
    ("How we are paid", """
<p>Lenders pay commission when a loan we arrange settles. The commission is paid by the lender, not by you, and does not change the interest rate or fees you pay.</p>
<ul>
  <li><strong>Upfront commission:</strong> a one-off payment, generally between 0.5% and 0.7% (plus GST) of the loan amount that settles.</li>
  <li><strong>Trail commission:</strong> an ongoing payment, generally between 0.1% and 0.2% (plus GST) a year of the outstanding loan balance, for as long as the loan is held.</li>
</ul>
<p>For loans arranged under Purple Circle's licence, lenders pay the commission to Purple Circle, which pays a share of it to us. For loans arranged under Home Loan Essentials Pty Ltd's licence, the commission is paid to Home Loan Essentials Pty Ltd.</p>
<p>Your Credit Proposal Disclosure document will show the actual commission, in dollars or as a percentage, for the loan we recommend. You can ask us how commission is worked out at any time.</p>
<p>If anyone referred you to us and we pay them for that referral, we will tell you who they are and how much they are paid, or how the payment is worked out.</p>
<!-- CONFIRM (licensee): commission ranges above (copied from our Terms), the payment flow between lender, Purple Circle and us,
     any clawback arrangements, and whether we currently pay any referral fees or receive any non-monetary benefits. -->
"""),
    ("Your privacy", """
<p>We collect personal information to help you with your loan application. We handle it under the Privacy Act 1988 and our <a href="/privacy.html">Privacy Policy</a>, which explains how we collect, use, share and protect your information and how you can access or correct it.</p>
"""),
    ("If you have a complaint", """
<p>If you are unhappy with our service, please tell us. We want to put it right.</p>
<p><strong>Step 1: Contact Jack.</strong> Call <a href="tel:0478938981">0478 938 981</a> or email <a href="mailto:jack@homeloanessentials.com.au">jack@homeloanessentials.com.au</a>. Most concerns can be sorted out quickly this way.</p>
<p><strong>Step 2: Contact our licensee.</strong> If your concern is not resolved, you can contact Purple Circle Financial Services' complaints team:</p>
<ul>
  <li>Phone: 1300 366 406</li>
  <li>Email: <a href="mailto:compliance@purplecfs.com.au">compliance@purplecfs.com.au</a></li>
  <li>Post: 14A Porter Street, Beaconsfield WA 6162</li>
</ul>
<p>We will acknowledge your complaint promptly and aim to give you a final response within 30 calendar days. If we need more time, we will tell you why.</p>
<p><strong>Step 3: Contact AFCA.</strong> If you are not satisfied with our response, or we have not responded within 30 days, you can contact the Australian Financial Complaints Authority (AFCA). AFCA provides a free and independent complaint resolution service.</p>
<ul>
  <li>Website: <a href="https://www.afca.org.au">www.afca.org.au</a></li>
  <li>Phone: 1800 931 678 (free call)</li>
  <li>Email: <a href="mailto:info@afca.org.au">info@afca.org.au</a></li>
  <li>Post: Australian Financial Complaints Authority, GPO Box 3, Melbourne VIC 3001</li>
</ul>
<p>Time limits may apply to complaints to AFCA, so you should act promptly or check the AFCA website for the time limit that applies to you.</p>
<!-- CONFIRM (licensee): complaints contact for loans arranged under Home Loan Essentials Pty Ltd's own licence (ACL 389160),
     and AFCA membership numbers for Purple Circle and Home Loan Essentials Pty Ltd if they are to be shown. -->
"""),
]
