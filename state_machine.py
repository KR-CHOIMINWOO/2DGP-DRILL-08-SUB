from event_to_string import event_to_string

class StateMachine:
    def __init__(self, start_state, rules):
        self.cur_state = start_state
        self.rules = rules
        self.cur_state.enter(('START', None))

    def update(self):
        self.cur_state.do()

    def draw(self):
        self.cur_state.draw()

    def handle_state_event(self, state_event):
        # if 현재 상태가 SLEEP이고 , state_event가 'SPACE'이면:
        #다음 상태는 IDLE이 되어야 한다. --> 이렇게 만들면 복잡해 질 수록 if가 힘들어짐
        #상태 변환 구현을 딕셔너리 데이터로 바꾸자
        for check_event in self.rules[self.cur_state].keys():
            if check_event(state_event): #만약 이게 true라면? -> state_event가 space다!
                self.next_state = self.rules[self.cur_state][check_event] #IDLE이 된다!
                self.cur_state.exit(state_event) #현재 상태에서 나감
                self.next_state.enter(state_event) #다음 상태로 들어감
                #현재 상태가 어떤 이벤트에 의해서 다음 상태로 바뀌었는지 정보를 표시(디버깅용)
                print(f'{self.cur_state.__class__.__name__} ======{event_to_string(state_event)}======> {self.next_state.__class__.__name__}')
                self.cur_state = self.next_state #현재 상태를 다음 상태로 바꿈
                return
        print(f'처리되지 않은 이벤트 {event_to_string(state_event)}가 있습니다')
