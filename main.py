total_chores=4
original_count= total_chores
print(f"You Have {original_count} chores to finish today!\n")

completed_count=0
chore_number=1

while chore_number <= total_chores:
    if chore_number==1:next_chore=" Make your Bed"
    elif chore_number==2:next_chore="Feed the Pet"
    elif chore_number==3:next_chore="Take out the trash"
    else: next_chore="Wash the Dishes"

    answer=input(f"Have you finished: {next_chore}? (yes/no):")

    if answer=="yes":
      completed_count+=1
      chore_number+=1
      print("Great Job! Chore completed.")
    else:
      print("Okay, finish it and check again!")

    print("Chores Remaining:", total_chores - completed_count)
    print()

print("==== ALL CHORES COMPLETE ====")
print("Great work finishing your entire checklist today!/n")

print("Now let's safely peek at an infinite loop....")
test_value=0
safety_counter=0
while test_value<=0:
    print("This condition never changes, so this would run forever!")
    safety_counter+=1
    if safety_counter==3:
        print("(Stopping here on purpose - a real infinite loop never stops on its own!)")
        break

print("\n==== CHORE CHECKLIST SUMMARY =====")
print("Chores Assigned Today:", original_count)
print("Chores Completed:", completed_count)
print("Chores Remaining", total_chores - completed_count)
print("===========================================")