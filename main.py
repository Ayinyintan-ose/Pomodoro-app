import FreeSimpleGUI as sg
import time

sg.theme('DarkPurple4')

label1 = sg.Text('Focus(min)')
input_box1 = sg.Input('', key='Focus')
label2 = sg.Text('Break(min)')
input_box2 = sg.Input('', key='Break')
label3 = sg.Text('Task(Optional)')
input_box3 = sg.Input('',key='Task',expand_x=True)


mode = sg.Text("Mode: ",font=("Helvetica", 16),justification="center",key="Mode",expand_x=True)
countdown = sg.Text('00.00', font=("Helvetica", 40),justification="center",key="TIMER",expand_x=True)
sessions = sg.Text("Completed sessions: 0",font=("Helvetica", 16),justification="center",key="Sessions",expand_x=True)



button1 = sg.Button('Start')
button2 = sg.Button('Pause')
button3 = sg.Button('Resume')
button4 = sg.Button('Reset')
button5 = sg.Button('Skip')


window = sg.Window('Timed Task Tracker', layout=[[label1,input_box1, label2, input_box2], [label3, input_box3],
                                                 [mode],[countdown],[sessions],[button1, button2, button3, button4,
                                                                                 button5]])

running = False
paused = False
focus_time = break_time = remaining = 0
mode = None
completed = 0



while True:
    event, values = window.read(timeout=1000)

    if event == sg.WIN_CLOSED:
        break
    if event == 'Start':
        focus_time = int(values['Focus']) * 60
        break_time = int(values['Break']) * 60
        task = values['Task']
        mode = sg.popup_get_text('Enter mode (Focus/Break)')
        if mode == 'Focus':
            remaining = focus_time
        elif mode == 'Break':
            remaining = break_time
        running, paused = True, False
        window['Mode'].update(f'Mode: {mode}')
    elif event == 'Pause':
        running, paused = False, True
    elif event == 'Resume':
        running, paused = True, False
    elif event == 'Reset':
        running, paused = False, False
        window['TIMER'].update("00:00")
        window['Mode'].update('Mode: None')
    elif event == 'Skip':
        pass

    if running:
        if remaining > 0 and not paused:
            remaining -= 1
            mins, secs = divmod(remaining, 60)
            window['TIMER'].update(f"{mins:02d}:{secs:02d}")
        else:
            if mode == 'Focus':
                completed += 1
                sg.popup('Time to take a break!')
                mode = 'Break'
                remaining = break_time
            elif mode == 'Break':
                sg.popup("Break over! Back to Focus.")
                mode = 'Focus'
                remaining = focus_time
            window['Mode'].update(f'Mode: {mode}')
            window['Sessions'].update(f'Completed sessions: {completed}')


window.close()