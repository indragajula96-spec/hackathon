import streamlit as st
from openai import OpenAI, RateLimitError, AuthenticationError

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Teacher's Lesson Plan Architect",
    page_icon="📚",
    layout="centered",
)

# ── Title & description ───────────────────────────────────────────────────────
st.title("📚 Teacher's Lesson Plan Architect")
st.markdown(
    "Generate a fully structured **40-minute lesson plan** in seconds using AI. "
    "Fill in the details below and click **Generate Lesson Plan**."
)
st.divider()

# ── Sidebar inputs ────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Lesson Details")

    grade = st.selectbox(
        "Grade Level",
        options=[3, 5, 8, 10],
        format_func=lambda g: f"Grade {g}",
    )

    subject = st.text_input(
        "Subject",
        placeholder="e.g. Mathematics, Science, English…",
    )

    topic = st.text_input(
        "Topic",
        placeholder="e.g. Fractions, Photosynthesis, Shakespeare…",
    )

    generate_btn = st.button("✨ Generate Lesson Plan", use_container_width=True, type="primary")

    st.divider()
    st.caption("Powered by GPT-4o mini · Built with Streamlit")


# ── Prompt builder ────────────────────────────────────────────────────────────
def build_prompt(grade: int, subject: str, topic: str) -> str:
    return f"""You are an experienced curriculum designer. Create a detailed, structured 40-minute lesson plan for the following:

- Grade: {grade}
- Subject: {subject}
- Topic: {topic}

Use exactly this structure and these markdown headings:

## 🎯 Learning Objectives
List 3–4 clear, measurable objectives using action verbs (Bloom's Taxonomy).

## 🚀 Introduction (5 minutes)
A hook or warm-up activity to engage students and activate prior knowledge.

## 📖 Explanation (15 minutes)
Step-by-step explanation of the topic with key concepts, vocabulary, and examples appropriate for Grade {grade}.

## 🎮 Interactive Activity (10 minutes)
A hands-on or collaborative activity that reinforces the lesson. Include clear instructions.

## ❓ Quiz Questions (5 questions with answers)
Provide 5 questions (mix of multiple-choice and short-answer) followed by their answers.

## 📝 Homework Assignment
One meaningful homework task that extends learning beyond the classroom.

---
Keep language clear and age-appropriate for Grade {grade} students. Be specific and practical."""


# ── API call ──────────────────────────────────────────────────────────────────
def generate_lesson_plan(grade: int, subject: str, topic: str) -> str:
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an expert educator and curriculum designer who creates engaging, practical lesson plans.",
            },
            {
                "role": "user",
                "content": build_prompt(grade, subject, topic),
            },
        ],
        temperature=0.7,
        max_tokens=2000,
    )

    return response.choices[0].message.content


# ── Main logic ────────────────────────────────────────────────────────────────
if generate_btn:
    # Validation
    if not subject.strip():
        st.warning("⚠️ Please enter a **Subject** before generating.")
        st.stop()
    if not topic.strip():
        st.warning("⚠️ Please enter a **Topic** before generating.")
        st.stop()

    # Generate
    with st.spinner("🧠 Crafting your lesson plan… this takes a few seconds."):
        try:
            lesson_plan = generate_lesson_plan(grade, subject.strip(), topic.strip())
        except AuthenticationError:
            st.error(
                "🔑 **Authentication Error:** Your OpenAI API key is invalid or missing. "
                "Please check your `secrets.toml` file."
            )
            st.stop()
        except RateLimitError:
            st.error(
                "⏳ **Rate Limit Reached:** You've hit the OpenAI API rate limit. "
                "Please wait a moment and try again."
            )
            st.stop()
        except Exception as e:
            st.error(f"❌ **Unexpected Error:** {e}")
            st.stop()

    # ── Display results ───────────────────────────────────────────────────────
    st.success("✅ Lesson plan generated successfully!")

    # Meta badge
    col1, col2, col3 = st.columns(3)
    col1.metric("Grade", f"Grade {grade}")
    col2.metric("Subject", subject.strip())
    col3.metric("Duration", "40 mins")

    st.divider()

    # Render the markdown lesson plan
    st.markdown(lesson_plan)

    st.divider()

    # Download button
    download_text = (
        f"# Lesson Plan: {topic.strip()}\n"
        f"**Grade:** {grade} | **Subject:** {subject.strip()} | **Duration:** 40 minutes\n\n"
        + lesson_plan
    )
    st.download_button(
        label="⬇️ Download Lesson Plan (.md)",
        data=download_text,
        file_name=f"lesson_plan_grade{grade}_{topic.strip().replace(' ', '_')}.md",
        mime="text/markdown",
        use_container_width=True,
    )

else:
    # Placeholder state
    st.info(
        "👈 Fill in the **Grade**, **Subject**, and **Topic** in the sidebar, "
        "then click **Generate Lesson Plan** to get started."
    )

    # Example cards
    st.markdown("### 💡 Example Lesson Plans You Can Create")
    ex1, ex2, ex3 = st.columns(3)
    with ex1:
        st.markdown("**Grade 3 · Math**\nUnderstanding Fractions")
    with ex2:
        st.markdown("**Grade 8 · Science**\nPhotosynthesis & Respiration")
    with ex3:
        st.markdown("**Grade 10 · English**\nAnalysing Shakespeare's Sonnets")
