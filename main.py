import cv2
import mediapipe as mp
import pyautogui 

scroll_sensitivity = 100    
orientation = 40  
click_distance = 40        
scroll_distance = 55    
scroll_sleep_time = 0.1    

cap=cv2.VideoCapture(0)
hand_detector = mp.solutions.hands.Hands()
drawing_utils=mp.solutions.drawing_utils
screen_width, screen_height=pyautogui.size()

window_name = 'Virtual Mouse'
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)

while True:
    _, frame=cap.read()
    frame=cv2.flip(frame, 1)
    frame_height, frame_width, _= frame.shape
    rgb_frame=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    output=hand_detector.process(rgb_frame)
    hands=output.multi_hand_landmarks
    
    if hands:
        for hand in hands:
            drawing_utils.draw_landmarks(frame, hand)
            landmarks = hand.landmark
            index_x, index_y = 0, 0
            thumb_x, thumb_y = 0, 0
            middle_x, middle_y = 0, 0
            raw_index_y = 0  
            raw_wrist_y = 0 

            for id, landmark in enumerate(landmarks):
                x = int(landmark.x * frame_width)
                y = int(landmark.y * frame_height)

                if id == 8: 
                    cv2.circle(img=frame, center=(x, y), radius=15, color=(0, 255, 255), thickness=-1) 
                    index_x = int(screen_width / frame_width * x)
                    index_y = int(screen_height / frame_height * y)
                    raw_index_y = y 

                if id == 4:
                    cv2.circle(img=frame, center=(x, y), radius=15, color=(0, 255, 255), thickness=-1) 
                    thumb_x = int(screen_width / frame_width * x)
                    thumb_y = int(screen_height / frame_height * y)
                
                if id == 12: 
                    cv2.circle(img=frame, center=(x, y), radius=15, color=(0, 255, 0), thickness=-1) 
                    middle_x = int(screen_width / frame_width * x)
                    middle_y = int(screen_height / frame_height * y)
                
                if id == 0: 
                    raw_wrist_y = y 
            
            click_dist = ((index_x - thumb_x)**2 + (index_y - thumb_y)**2)**0.5
            scroll_dist = ((index_x - middle_x)**2 + (index_y - middle_y)**2)**0.5

            if click_dist < click_distance :
                pyautogui.click()
                pyautogui.sleep(1)

            elif scroll_dist < scroll_distance:
                orientation_diff = raw_index_y - raw_wrist_y
                
                if orientation_diff < -orientation:
                    pyautogui.scroll(scroll_sensitivity)
                    pyautogui.sleep(scroll_sleep_time) 
                        
                elif orientation_diff > orientation: 
                    pyautogui.scroll(-scroll_sensitivity)
                    pyautogui.sleep(scroll_sleep_time)
            else:
                pyautogui.moveTo(index_x, index_y) 

    cv2.imshow(window_name, frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()