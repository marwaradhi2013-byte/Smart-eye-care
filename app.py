"""SMART EYE CARE — Python web application for a school design project."""
import base64
import io
import csv
import math
import struct
import time
import wave

# Original illustrated student from the project poster, stored locally in the app.
STUDENT_ART = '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'

WORK_SECONDS = 20 * 60
BREAK_SECONDS = 20
QUESTIONS = [
    'Do you follow the 20-20-20 rule?',
    'Do you blink regularly?',
    'Do you keep a safe distance from your phone?',
]
TIPS = [
    ('20-20-20 rule', 'Every 20 minutes, look about 6 metres away for 20 seconds.'),
    ('Blink regularly', 'Remember to blink while using your phone to reduce eye dryness.'),
    ('Keep a safe distance', 'Keep your phone at least 30 cm away from your eyes.'),
]


def quiz_result(answers):
    # One point for each healthy habit, as in the original Python program.
    if len(answers) != 3 or any(answer not in ('Yes', 'No') for answer in answers):
        raise ValueError('Answer all three questions with Yes or No.')
    score = 0
    for answer in answers:
        if answer == 'Yes':
            score += 1
    if score == 3:
        message = 'Excellent! Keep up your healthy eye habits.'
    elif score == 1 or score == 2:
        message = 'Good! Improve your eye care habits.'
    else:
        message = 'Start practicing healthy habits today!'
    return score, message


def remaining(deadline, now):
    return max(0, math.ceil(deadline - now))


def fresh_timer():
    return dict(phase='work', left=WORK_SECONDS, running=False,
                deadline=0.0, alert=False)


def advance_timer(timer, now):
    """Update timer against a monotonic clock, rather than counting UI refreshes."""
    if not timer['running']:
        return False
    timer['left'] = remaining(timer['deadline'], now)
    if timer['left'] > 0:
        return False
    timer['alert'] = True
    if timer['phase'] == 'work':
        timer.update(phase='break', left=BREAK_SECONDS,
                     running=False, deadline=0.0)
    else:
        timer.update(phase='done', running=False, left=0)
    return True


def chime():
    """Generate a short, original notification tone as WAV bytes."""
    buffer = io.BytesIO()
    rate = 16000
    with wave.open(buffer, 'wb') as sound:
        sound.setparams((1, 2, rate, 0, 'NONE', 'not compressed'))
        frames = bytearray()
        for i in range(int(rate * .38)):
            t = i / rate
            envelope = min(1, t / .02, (.38 - t) / .08)
            sample = int(8000 * max(0, envelope) * math.sin(2 * math.pi * 660 * t))
            frames.extend(struct.pack('<h', sample))
        sound.writeframes(frames)
    return buffer.getvalue()


def main():
    import streamlit as st
    st.set_page_config(page_title='SMART EYE CARE', page_icon='👁️', layout='centered')
    st.markdown('''<style>
    .block-container {max-width: 760px; padding-top: 2rem; padding-bottom: 2rem;}
    .hero {background: linear-gradient(135deg,#104C3A,#287A59); color:white;
           padding: 28px 18px; text-align:center; border-radius:24px; margin-bottom:16px;}
    .hero h1 {font-size:clamp(1.7rem,5vw,2.6rem); color:white; padding:0; margin:0;}
    .hero p {color:#E2F5E8; margin:8px 0 0;}
    .hero svg {width:68px;height:48px;margin-bottom:8px;}
    .timer-card {background:#E4F5E9;color:#164B37;border-radius:22px;
                 text-align:center;padding:24px 8px;margin:12px 0;}
    .clock {font-size:clamp(3.6rem,13vw,6rem);line-height:1.1;font-weight:750;
            font-variant-numeric:tabular-nums;letter-spacing:0.02em;}
    .eyebrow {font-size:0.9rem;font-weight:650;letter-spacing:0.08em;}
    .stButton button, .stFormSubmitButton button {border-radius:13px;min-height:46px;}
    .rule-card {background:#F0F8F2;color:#174A34;border:1px solid #BFDCC8;
                border-radius:16px;padding:14px;text-align:center;}
    .rule-card strong {display:block;font-size:1.8rem;}
    @media(max-width:520px){.block-container{padding-left:1rem;padding-right:1rem;padding-top:1rem;}}
    .stApp {background: linear-gradient(165deg,#F7FCF8,#EAF5ED); color:#173D32; color-scheme: light;}
    .stApp h1,.stApp h2,.stApp h3 {color:#174E3D;}
    .hero {box-shadow:0 12px 28px rgba(16,76,58,.12);border:1px solid #3B8E6D;}
    .hero h1 {color:white;}
    .hero .tag {display:inline-block;border:1px solid #9FCFB5;border-radius:20px;padding:4px 12px;font-size:11px;letter-spacing:.09em;}
    .stButton button {background:#FFFFFF;color:#16563E;border:1px solid #B1D5BF;font-weight:650;}
    .stButton button:hover {border-color:#277A57;color:#16563E;background:#E1F3E7;}
    .stButton button[kind="primary"],.stFormSubmitButton button[kind="primary"] {background:#185D43;color:white;border-color:#185D43;}
    [data-testid="stVerticalBlockBorderWrapper"] {border-radius:20px;}
    [data-testid="stImage"] img {border-radius:24px;}
    .feature-icon {font-size:2rem;display:inline-block;background:#DDF2E3;border-radius:16px;padding:8px 14px;margin-bottom:4px;}
    .welcome-label {font-size:.78rem;font-weight:700;letter-spacing:.13em;color:#347657;}
    .welcome-copy {font-size:1rem;line-height:1.6;color:#365B4A;}
    @media(max-width:520px){.hero{padding:20px 12px;}.rule-card{padding:8px 2px;}.rule-card strong{font-size:1.35rem;}}
    </style>''', unsafe_allow_html=True)

    if 'timer' not in st.session_state:
        st.session_state.timer = fresh_timer()
    if 'page' not in st.session_state:
        st.session_state.page = 'Home'
    if 'completed' not in st.session_state:
        st.session_state.completed = 0
    if 'sound' not in st.session_state:
        st.session_state.sound = True
    if 'quiz' not in st.session_state:
        st.session_state.quiz = None
    if 'quiz_round' not in st.session_state:
        st.session_state.quiz_round = 0

    def pause_timer():
        timer = st.session_state.timer
        if timer['running']:
            was_done = timer['phase'] == 'done'
            advance_timer(timer, time.monotonic())
            if not was_done and timer['phase'] == 'done':
                st.session_state.completed += 1
            timer['running'] = False

    def navigate(page=None):
        if page is not None:
            st.session_state.page = page
        if st.session_state.page != 'Timer':
            pause_timer()

    st.markdown('''<div class="hero">
    <svg viewBox="0 0 100 64" fill="none" stroke="#E1F7E7" stroke-width="4" stroke-linecap="round">
    <path d="M5 34 Q50 -12 95 34 Q50 78 5 34Z"/><circle cx="50" cy="34" r="13"/>
    <path d="M50 2 V8 M25 7 L29 13 M75 7 L71 13"/></svg>
    <div class="tag">YOUR DAILY EYE WELLNESS</div><h1>SMART EYE CARE</h1><p>Smart habits, healthier eyes!</p>
    </div>''', unsafe_allow_html=True)
    st.radio('Choose a service', ['Home', 'Timer', 'Test', 'Tips', 'Feedback'],
             horizontal=True, key='page', on_change=navigate)
    page = st.session_state.page

    if page == 'Home':
        with st.container(border=True):
            picture, intro = st.columns([1, 1.45], vertical_alignment='center')
            with picture:
                st.image(base64.b64decode(STUDENT_ART), width=180)
            with intro:
                st.markdown('<div class="welcome-label">WELCOME TO YOUR SMART ROUTINE</div>', unsafe_allow_html=True)
                st.subheader('Hello, smart student!')
                st.markdown('<div class="welcome-copy">Give your eyes a little love. Build healthy screen habits, one small break at a time.</div>', unsafe_allow_html=True)
                st.button('Start my eye care routine', type='primary', use_container_width=True,
                          on_click=navigate, args=('Timer',))

        st.markdown('### Your wellness tools')
        cards = st.columns(3)
        for col, (name, icon, description, detail) in zip(cards, [
            ('Timer', '⏱️', 'Eye rest timer', '20 min + 20 sec'),
            ('Test', '✅', 'Check your habits', '3 quick questions'),
            ('Tips', '💡', 'Healthy screen habits', '3 practical tips')]):
            with col:
                with st.container(border=True):
                    st.markdown(f'<span class="feature-icon">{icon}</span>', unsafe_allow_html=True)
                    st.markdown(f'**{description}**')
                    st.caption(detail)
                    st.button(f'Open {name}', key=f'open_{name}', use_container_width=True,
                              on_click=navigate, args=(name,))
        st.markdown('### The 20-20-20 rule')
        cols = st.columns(3)
        for col, (number, label) in zip(cols, [('20', 'minutes'), ('20', 'feet ≈ 6 m'), ('20', 'seconds')]):
            col.markdown(f'<div class="rule-card"><strong>{number}</strong>{label}</div>', unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown('**🌱 My progress**')
            st.metric('Eye breaks completed this session', st.session_state.completed)
            st.markdown('**💬 Your voice matters!**')
            st.caption('Help us improve the student project by sharing your feedback.')
            st.button('Share my feedback', use_container_width=True,
                      on_click=navigate, args=('Feedback',))

    elif page == 'Timer':
        st.subheader('Eye Rest Timer')
        st.toggle('Sound alert (if supported by your browser)', key='sound')
        st.caption('Keep this page open and your device awake. Switching services pauses the timer.')
        timer = st.session_state.timer

        @st.fragment(run_every=1 if timer['running'] else None)
        def timer_panel():
            timer = st.session_state.timer
            if advance_timer(timer, time.monotonic()):
                if timer['phase'] == 'done':
                    st.session_state.completed += 1
                st.rerun()
            phase = timer['phase']
            left = timer['left']
            label = {'work': 'SCREEN TIME', 'break': 'EYE REST', 'done': 'COMPLETE'}[phase]
            st.markdown(f'<div class="timer-card"><div class="eyebrow">{label}</div>'
                        f'<div class="clock">{left // 60:02d}:{left % 60:02d}</div></div>', unsafe_allow_html=True)
            total = WORK_SECONDS if phase == 'work' else BREAK_SECONDS
            st.progress(max(0.0, min(1.0, 1 - left / total)))
            if phase == 'break':
                st.warning('Look at something about 6 metres (20 feet) away for 20 seconds. Press Start eye break when ready.')
            elif phase == 'done':
                st.success('Well done! You have completed an eye break.')
            else:
                st.info('The 20-minute timer starts when you press Start. Take an eye break when the time is up.')
            if timer['alert']:
                if st.session_state.sound:
                    st.audio(chime(), format='audio/wav', autoplay=True)
                timer['alert'] = False
            col1, col2 = st.columns(2)
            if phase == 'done':
                if col1.button('Use timer again', type='primary', use_container_width=True):
                    st.session_state.timer = fresh_timer()
                    st.session_state.timer.update(running=True, deadline=time.monotonic() + WORK_SECONDS)
                    st.rerun()
            elif timer['running']:
                if col1.button('Pause', use_container_width=True):
                    pause_timer()
                    st.rerun()
            else:
                title = ('Start 20-minute timer' if phase == 'work' and left == WORK_SECONDS
                         else 'Start eye break' if phase == 'break' and left == BREAK_SECONDS
                         else 'Resume')
                if col1.button(title, type='primary', use_container_width=True):
                    timer.update(running=True, deadline=time.monotonic() + left)
                    st.rerun()
            if col2.button('Reset', use_container_width=True):
                st.session_state.timer = fresh_timer()
                st.rerun()
            st.caption(f"Eye breaks completed in this session: {st.session_state.completed}")
        timer_panel()

    elif page == 'Test':
        st.subheader('Eye Care Quiz')
        st.write('Choose Yes or No for each question. This is a habit check, not a medical test.')
        with st.form('quiz_form'):
            answers = []
            for i, question in enumerate(QUESTIONS):
                answers.append(st.radio(f'{i + 1}. {question}', ['Yes', 'No'],
                    index=None, horizontal=True, key=f'q_{st.session_state.quiz_round}_{i}'))
            if st.form_submit_button('Show my result', type='primary', use_container_width=True):
                if None in answers:
                    st.session_state.quiz = None
                    st.warning('Please answer all three questions.')
                else:
                    st.session_state.quiz = quiz_result(answers)
        if st.session_state.quiz is not None:
            score, message = st.session_state.quiz
            st.metric('Your score', f'{score}/3')
            st.progress(score / 3)
            if score == 3:
                st.success(message)
            else:
                st.info(message)
            if st.button('Try again', use_container_width=True):
                st.session_state.quiz = None
                st.session_state.quiz_round += 1
                st.rerun()

    elif page == 'Tips':
        st.subheader('Smart Eye Care Tips')
        for i, (title, tip) in enumerate(TIPS, 1):
            with st.container(border=True):
                st.markdown(f'**{i}. {title}**')
                st.write(tip)
        st.success('Smart habits, healthier eyes!')

    elif page == 'Feedback':
        st.subheader('Help us improve Eye Care')
        st.write('After trying the app, share your opinion for the school project (Criterion D).')
        st.caption('Do not enter names or health information. Nothing is automatically submitted to the student. You can download your answers and share them voluntarily.')
        with st.form('feedback_form'):
            ease = st.radio('How easy was the app to use? (1 = difficult, 5 = easy)', [1, 2, 3, 4, 5], index=None, horizontal=True)
            encouraged = st.radio('Did the app encourage you to take eye breaks?', ['Yes', 'No'], index=None, horizontal=True)
            feature = st.radio('Which feature did you like most?', ['Timer', 'Test', 'Tips'], index=None)
            improvement = st.radio('What should we improve?', ['Design', 'Timer controls', 'More tips', 'Nothing'], index=None)
            if st.form_submit_button('Prepare my feedback', type='primary', use_container_width=True):
                if None in (ease, encouraged, feature, improvement):
                    st.warning('Please answer all four questions.')
                else:
                    output = io.StringIO()
                    writer = csv.writer(output)
                    writer.writerow(['Ease (1-5)', 'Encouraged', 'Favourite feature', 'Improvement'])
                    writer.writerow([ease, encouraged, feature, improvement])
                    st.session_state.feedback = output.getvalue()
        if 'feedback' in st.session_state:
            st.success('Your anonymous feedback is ready to download.')
            st.download_button('Download feedback (CSV)', st.session_state.feedback, 'eye_care_feedback.csv', 'text/csv', use_container_width=True)

    st.divider()
    st.caption('MYP Year 3 · Digital Design · Student project')
    st.caption('Built with Python + Streamlit. Based on the original Eye Care algorithm.')
    st.caption('Educational project · No accounts required. Progress is kept only for the active session; feedback is exported only when requested.')


if __name__ == '__main__':
    main()
