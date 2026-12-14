
import streamlit as st
import joblib

from risk_indicators import detect_risk_indicators


# ==========================================
# 1. LOAD TRAINED MODEL AND VECTORIZER
# ==========================================

model = joblib.load("models/spam_model.pkl")

vectorizer = joblib.load("models/tfidf_vectorizer.pkl")


# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️",
    layout="centered"
)


# ==========================================
# 3. CUSTOM STYLING
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0f172a;
    color: white;
}

h1, h2, h3 {
    color: #60a5fa;
}

.stTextArea textarea {
    background-color: #1e293b;
    color: white;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    width: 100%;
    height: 45px;
}

.stButton button:hover {
    background-color: #1d4ed8;
    color: white;
}

.result-box {
    padding: 18px;
    border-radius: 10px;
    margin: 12px 0;
    font-size: 17px;
}

.low-risk {
    background-color: #103528;
    color: #4ade80;
}

.medium-risk {
    background-color: #332b16;
    color: #facc15;
}

.high-risk {
    background-color: #451f24;
    color: #f87171;
}

.info-box {
    background-color: #1e293b;
    padding: 18px;
    border-radius: 10px;
    color: #93c5fd;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. APP TITLE
# ==========================================

st.title("🛡️ ScamShield AI")

st.caption("AI-powered SMS spam and scam detection")

st.markdown("Enter a message below to analyze it.")


# ==========================================
# 5. MESSAGE INPUT
# ==========================================

message = st.text_area(
    "Enter SMS message",
    height=150,
    placeholder="Paste your suspicious message here..."
)


# ==========================================
# 6. ANALYZE MESSAGE
# ==========================================

if st.button("🔍 Analyze Message", use_container_width=True):

    if message.strip() == "":

        st.warning("Please enter a message first.")

    else:

        # ----------------------------------
        # 6.1 TEXT FEATURE EXTRACTION
        # ----------------------------------

        message_vector = vectorizer.transform([message])


        # ----------------------------------
        # 6.2 MACHINE LEARNING PREDICTION
        # ----------------------------------

        prediction = model.predict(message_vector)[0]

        probabilities = model.predict_proba(message_vector)[0]

        # Get probabilities using actual model class names
        probability_by_class = dict(
            zip(model.classes_, probabilities)
        )

        normal_probability = (
            probability_by_class.get("ham", 0) * 100
        )

        spam_probability = (
            probability_by_class.get("spam", 0) * 100
        )

        confidence = max(probabilities) * 100


        # ----------------------------------
        # 6.3 RULE-BASED RISK DETECTION
        # ----------------------------------

        risk_indicators = detect_risk_indicators(message)

        risk_score = len(risk_indicators)


        # ----------------------------------
        # 6.4 COMBINED RISK ASSESSMENT
        # ----------------------------------

        if prediction == "spam" and risk_score >= 2:

            risk_level = "HIGH"

        elif prediction == "spam" or risk_score >= 2:

            risk_level = "MEDIUM"

        else:

            risk_level = "LOW"


        # ==================================
        # 7. ANALYSIS RESULT
        # ==================================

        st.markdown("---")

        st.subheader("Analysis Result")

        if prediction == "spam":

            st.markdown(
                '<div class="result-box high-risk">'
                '🚨 SPAM MESSAGE DETECTED!'
                '</div>',
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                '<div class="result-box low-risk">'
                '✅ This message appears to be NORMAL.'
                '</div>',
                unsafe_allow_html=True
            )


        # ==================================
        # 8. DETECTION DETAILS
        # ==================================

        st.subheader("Detection Details")

        col1, col2 = st.columns(2)

        with col1:

            st.caption("ML Classification")

            st.title(prediction.upper())

        with col2:

            st.caption("Risk Assessment")

            st.title(risk_level)


        # ==================================
        # 9. MODEL CONFIDENCE
        # ==================================

        st.subheader("Model Confidence")

        st.metric(
            "Prediction Confidence",
            f"{confidence:.2f}%"
        )


        # ==================================
        # 10. PREDICTION PROBABILITY
        # ==================================

        st.subheader("Prediction Probability")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Normal Message",
                f"{normal_probability:.2f}%"
            )

        with col2:

            st.metric(
                "Spam Message",
                f"{spam_probability:.2f}%"
            )


        # ==================================
        # 11. SCAM RISK ASSESSMENT
        # ==================================

        st.markdown("---")

        st.subheader("🚦 Scam Risk Assessment")

        if risk_level == "LOW":

            st.markdown(
                '<div class="result-box low-risk">'
                '🟢 Risk Level: LOW'
                '</div>',
                unsafe_allow_html=True
            )

        elif risk_level == "MEDIUM":

            st.markdown(
                '<div class="result-box medium-risk">'
                '🟡 Risk Level: MEDIUM'
                '</div>',
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                '<div class="result-box high-risk">'
                '🔴 Risk Level: HIGH'
                '</div>',
                unsafe_allow_html=True
            )


        # ==================================
        # 12. RISK SCORE
        # ==================================

        st.caption("Risk Score")

        st.title(f"{risk_score} indicators detected")


        # ==================================
        # 13. RISK INDICATORS
        # ==================================

        st.subheader("🛡️ Scam Risk Indicators")

        if risk_indicators:

            st.write("Potential warning signs detected:")

            for indicator in risk_indicators:

                st.markdown(
                    f'<div class="result-box medium-risk">'
                    f'⚠️ {indicator}'
                    f'</div>',
                    unsafe_allow_html=True
                )

        else:

            st.success(
                "No rule-based risk indicators detected."
            )


        # ==================================
        # 14. SAFETY RECOMMENDATION
        # ==================================

        st.markdown("---")

        st.subheader("Safety Recommendation")

        if risk_level == "HIGH":

            st.error(
                "High-risk message detected. "
                "Do not click suspicious links, share "
                "credentials, or transfer money. "
                "Verify through official channels."
            )

        elif risk_level == "MEDIUM":

            st.warning(
                "Be cautious. Check the sender's identity "
                "and verify any requests through official channels."
            )

        elif prediction == "spam":

            st.warning(
                "This message was classified as spam. "
                "Avoid responding to suspicious messages."
            )

        else:

            st.info(
                "No obvious warning signs were detected. "
                "Always verify unexpected requests independently."
            )


        # ==================================
        # 15. DISCLAIMER
        # ==================================

        st.markdown("---")

        st.caption(
            "ScamShield AI uses machine learning and "
            "keyword-based risk indicators. These results "
            "are not proof that a message is safe or fraudulent. "
            "Predictions may be incorrect."
        )
