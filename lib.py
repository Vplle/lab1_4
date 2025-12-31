def count_common_elements(*lists):
    """
    Возвращает количество элементов, присутствующих во всех переданных списках.
    """
    if len(lists) < 2:
        return 0

    common = set(lists[0])
    for lst in lists[1:]:
        common.intersection_update(lst)

    return len(common)
"2"

def main():
    list1 = [1, 2, 3, 4]
    list2 = [3, 4, 5, 6]
    list3 = [4, 5, 6, 7]

    result = count_common_elements(list1, list2, list3)
    print(f"Общих элементов: {result}")


if __name__ == "__main__":
    main()