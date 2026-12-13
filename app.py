"""SMART EYE CARE — Python web application for a school design project."""
import io
import csv
import math
import struct
import time
import wave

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
    <h1>SMART EYE CARE</h1><p>Smart habits, healthier eyes!</p>
    </div>''', unsafe_allow_html=True)
    st.radio('Choose a service', ['Home', 'Timer', 'Test', 'Tips', 'Feedback'],
             horizontal=True, key='page', on_change=navigate)
    page = st.session_state.page

    if page == 'Home':
        st.subheader('Welcome to Eye Care!')
        st.write('Build healthier screen habits, one small break at a time.')
        for name, icon, description in [
            ('Timer', '⏱️', 'Take a short eye break every 20 minutes.'),
            ('Test', '✅', 'Check your habits with three quick questions.'),
            ('Tips', '💡', 'Discover three simple eye care habits.')]:
            with st.container(border=True):
                st.markdown(f'**{icon} {name}**')
                st.write(description)
                st.button(f'Open {name}', key=f'open_{name}', use_container_width=True,
                          on_click=navigate, args=(name,))
        st.markdown('#### Remember the 20-20-20 rule')
        cols = st.columns(3)
        for col, (number, label) in zip(cols, [('20', 'minutes'), ('20', 'feet ≈ 6 m'), ('20', 'seconds')]):
            col.markdown(f'<div class="rule-card"><strong>{number}</strong>{label}</div>', unsafe_allow_html=True)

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
