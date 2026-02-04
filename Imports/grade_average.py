def calculate_avg(homework_assignment_grades):
    sum1=0

    for i in homework_assignment_grades:
        sum1+=homework_assignment_grades[i]
    final_avg=sum1/len(homework_assignment_grades)
    print(final_avg)