
from sorting import selection_sort

class StudentsGrades:
    def __init__(self, scores):
        self.scores = scores
        self._sorted_scores = None

    def get_by_index(self, index):
        return self.scores[index]

    def count(self):
        return len(self.scores)

    def get_grade(self, index):

        if self.scores[index] >= 90:
            print("A")
        elif self.scores[index]>= 80:
            print("B")
        elif self.scores[index] >= 70:
            print("C")
        elif self.scores[index] >= 60:
            print("D")
        elif self.scores[index] >= 50:
            print("E")
        else:
            print("F")
        return self.scores[index]

    # def find(score):

    def find(self, searched_score):
        if searched_score in self.scores:
            return self.scores.index(searched_score)
        return None

    def get_sorted(self):

        # scores = self.scores[:]
        # for self.scores in range(len(scores)):
        #     has_changed = False
        #     for score_sort in range(0, len(scores) - self.scores - 1):
        #         if scores[score_sort] > scores[score_sort + 1]:
        #             has_changed = True
        #             scores[score_sort], scores[score_sort + 1] = scores[score_sort + 1], scores[score_sort]
        #     if not has_changed:
        #         break

        return selection_sort(self.scores)


# results = StudentsGrades([85, 42, 91, 67, 50, 73, 100, 38, 58])
# print(results.count())          # 9
# print(results.get_by_index(2))  # 91
# print(results.scores)           # [85, 42, 91, 67, 50, 73, 100, 38, 58]
#
# print(results.get_grade(2))  # A (91 bodů)
# print(results.get_grade(6))  # A (100 bodů)
# print(results.get_grade(7))  # F (38 bodů)
#
# print(results.find(100))  # [6]
# print(results.find(50))   # [4]
# print(results.find(77))   # [None]
#
# print(results.get_sorted())   # [38, 42, 50, 58, 67, 73, 85, 91, 100]
# print(results.scores)         # [85, 42, 91, 67, 50, 73, 100, 38, 58]  ← beze změny

print(results.find_sorted(91))   # sorting…  → index 7
print(results.find_sorted(50))   # → index 2 (už neřadí)
print(results.find_sorted(77))   # → None  (77 tam není)
