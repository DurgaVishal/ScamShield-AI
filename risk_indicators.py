
import re


def detect_risk_indicators(message):

    indicators = []

    # Convert message to lowercase
    message = message.lower()

    # ==========================================
    # 1. URGENCY AND THREAT DETECTION
    # ==========================================

    urgency_patterns = [
        r"\burgent\b",
        r"\bimmediately\b",
        r"\bact now\b",
        r"\blimited time\b",
        r"\bwithin \d+ hours?\b",
        r"\baccount will be blocked\b",
        r"\baccount blocked\b",
        r"\baccount suspended\b",
        r"\bdo not ignore\b",
        r"\blast warning\b",
        r"\bfinal warning\b",
        r"\bexpires today\b"
    ]

    if any(re.search(pattern, message) for pattern in urgency_patterns):
        indicators.append("Urgency or threatening language detected")


    # ==========================================
    # 2. SUSPICIOUS LINK DETECTION
    # ==========================================

    url_pattern = r"(https?://|www\.)\S+"

    if re.search(url_pattern, message):
        indicators.append("Suspicious link detected")


    # ==========================================
    # 3. OTP AND VERIFICATION THEFT
    # ==========================================

    otp_patterns = [
        r"\bshare\b.{0,30}\botp\b",
        r"\bsend\b.{0,30}\botp\b",
        r"\bprovide\b.{0,30}\botp\b",
        r"\breveal\b.{0,30}\botp\b",
        r"\benter\b.{0,30}\botp\b",
        r"\bshare\b.{0,30}verification code\b",
        r"\bsend\b.{0,30}verification code\b",
        r"\bprovide\b.{0,30}verification code\b",
        r"\bshare\b.{0,30}one time password\b"
    ]

    if any(re.search(pattern, message) for pattern in otp_patterns):
        indicators.append("Possible OTP or verification code theft detected")


    # ==========================================
    # 4. FAKE REWARD AND PRIZE DETECTION
    # ==========================================

    reward_patterns = [
        r"\bwon a prize\b",
        r"\byou are a winner\b",
        r"\bclaim your reward\b",
        r"\bfree gift\b",
        r"\bcash prize\b",
        r"\bfree iphone\b",
        r"\bselected as a winner\b",
        r"\bclaim your prize\b",
        r"\bcongratulations.{0,40}won\b"
    ]

    if any(re.search(pattern, message) for pattern in reward_patterns):
        indicators.append("Possible fake reward or prize detected")


    # ==========================================
    # 5. FINANCIAL FRAUD DETECTION
    # ==========================================

    financial_patterns = [
        r"\bbank account\b",
        r"\baccount.{0,30}(blocked|suspended|frozen)\b",
        r"\bcredit card\b",
        r"\bdebit card\b",
        r"\bupdate.{0,20}bank details\b",
        r"\bverify.{0,30}(bank|account)\b",
        r"\bpayment failed\b",
        r"\brefund\b",
        r"\btransfer money\b",
        r"\bunauthorized transaction\b",
        r"\bkyc\b",
        r"\bnet banking\b"
    ]

    if any(re.search(pattern, message) for pattern in financial_patterns):
        indicators.append("Possible financial fraud detected")


    # ==========================================
    # 6. PERSONAL INFORMATION THEFT
    # ==========================================

    personal_info_patterns = [
        r"\bshare\b.{0,30}(password|pin)\b",
        r"\bsend\b.{0,30}(password|pin)\b",
        r"\bprovide\b.{0,30}(password|pin)\b",
        r"\benter\b.{0,30}(password|pin)\b",
        r"\bconfirm your password\b",
        r"\bverify your identity\b",
        r"\bupdate your personal details\b",
        r"\bshare your card details\b",
        r"\benter your card number\b"
    ]

    if any(re.search(pattern, message) for pattern in personal_info_patterns):
        indicators.append("Possible personal or credential theft detected")


    # ==========================================
    # 7. RETURN DETECTED INDICATORS
    # ==========================================

    return indicators


# ==========================================
# 8. TEST THE FUNCTION
# ==========================================

if __name__ == "__main__":

    test_message = (
        "Urgent! Your bank account will be blocked. "
        "Verify your account immediately."
    )

    result = detect_risk_indicators(test_message)

    print("\nScamShield AI - Risk Detection Test")
    print("----------------------------------")

    if result:

        for indicator in result:
            print("[WARNING]", indicator)

        print("\nTotal indicators detected:", len(result))

    else:
        print("No risk indicators detected.")
