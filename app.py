"""SMART EYE CARE — Python web application for a school design project."""
import base64
import io
import csv
import math
import struct
import time
import wave

# Solo anime student illustration with transparent background, embedded in the app.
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
                st.image(base64.b64decode(STUDENT_ART), width=190)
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
    st.markdown('''<div dir="ltr" style="text-align:center;background:#E4F5E9;color:#185D43;border:1px solid #BFDCC8;border-radius:18px;padding:16px;margin:12px 0;line-height:1.9;">
    <strong>Developed by: Marwa Almoallem – 8B</strong><br>
    Supervised by: Ms. Siham Al Shehabi
    </div>''', unsafe_allow_html=True)
    st.caption('MYP Year 3 · Digital Design · Student project')
    st.caption('Built with Python + Streamlit. Based on the original Eye Care algorithm.')
    st.caption('Educational project · No accounts required. Progress is kept only for the active session; feedback is exported only when requested.')


if __name__ == '__main__':
    main()
