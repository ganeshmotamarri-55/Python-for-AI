has_completed_basics = True
has_submitted_assignment = True
is_banned = False
score = 61

if has_completed_basics and has_submitted_assignment:
    print("eligible_for_next_topic ",True)
else :
    print("eligible_for_next_topic ",False)
 
if not has_submitted_assignment or score > 60 :
    print("needs attentions ",True)

else :
    print("needs attentions ",False)
 
if not is_banned :
    print("can_access_course ",True)
else :
    print("can_access_course ",False)