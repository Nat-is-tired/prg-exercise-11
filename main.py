
from students_grades import StudentsGrades

def main():
    results = StudentsGrades([85, 42, 91, 67, 50, 73, 100, 38, 58])
    print(f"Pocet znamek:", results.count())

    index = 2
    print(f"Znamka cislo {index}: {result.get_grades(index)}")

    searched = 4
    print(f"Znamka {searched} je na indexu: {results.find(searched)}")

    # for result in enumerate(results):
    #     print(f"Student {index}: {result} points - {get_grade}")


    return

if __name__ == "__main__":
    main()

