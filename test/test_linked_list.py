"""
链表工具类的单元测试

使用 Python 标准库 unittest。
运行方式: python -m unittest test/test_linked_list.py -v
"""

import unittest
from utils.linked_list import Node, LinkedList


class TestNode(unittest.TestCase):
    """节点类测试"""

    def test_node_creation(self):
        node = Node(10)
        self.assertEqual(node.data, 10)
        self.assertIsNone(node.next)

    def test_node_repr(self):
        node = Node(42)
        self.assertEqual(repr(node), "Node(42)")

    def test_node_with_string(self):
        node = Node("hello")
        self.assertEqual(node.data, "hello")


class TestLinkedListInit(unittest.TestCase):
    """链表初始化测试"""

    def test_empty_init(self):
        ll = LinkedList()
        self.assertTrue(ll.is_empty())
        self.assertEqual(len(ll), 0)
        self.assertEqual(ll.to_list(), [])

    def test_init_with_list(self):
        ll = LinkedList([1, 2, 3])
        self.assertEqual(len(ll), 3)
        self.assertEqual(ll.to_list(), [1, 2, 3])

    def test_init_with_empty_list(self):
        ll = LinkedList([])
        self.assertTrue(ll.is_empty())
        self.assertEqual(len(ll), 0)


class TestLinkedListAppend(unittest.TestCase):
    """追加操作测试"""

    def test_append_to_empty(self):
        ll = LinkedList()
        ll.append(1)
        self.assertEqual(len(ll), 1)
        self.assertEqual(ll.to_list(), [1])

    def test_append_multiple(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        self.assertEqual(ll.to_list(), [1, 2, 3])
        self.assertEqual(len(ll), 3)

    def test_append_returns_node(self):
        ll = LinkedList()
        node = ll.append(99)
        self.assertIsInstance(node, Node)
        self.assertEqual(node.data, 99)


class TestLinkedListPrepend(unittest.TestCase):
    """头部插入测试"""

    def test_prepend_to_empty(self):
        ll = LinkedList()
        ll.prepend(1)
        self.assertEqual(ll.to_list(), [1])

    def test_prepend_multiple(self):
        ll = LinkedList([2, 3])
        ll.prepend(1)
        ll.prepend(0)
        self.assertEqual(ll.to_list(), [0, 1, 2, 3])

    def test_prepend_returns_node(self):
        ll = LinkedList()
        node = ll.prepend(42)
        self.assertEqual(node.data, 42)


class TestLinkedListInsertAfter(unittest.TestCase):
    """指定位置插入测试"""

    def setUp(self):
        self.ll = LinkedList([1, 2, 4])

    def test_insert_after_middle(self):
        self.ll.insert_after(2, 3)
        self.assertEqual(self.ll.to_list(), [1, 2, 3, 4])

    def test_insert_after_head(self):
        self.ll.insert_after(1, 99)
        self.assertEqual(self.ll.to_list(), [1, 99, 2, 4])

    def test_insert_after_tail(self):
        self.ll.insert_after(4, 5)
        self.assertEqual(self.ll.to_list(), [1, 2, 4, 5])

    def test_insert_after_not_found(self):
        with self.assertRaises(ValueError):
            self.ll.insert_after(999, 0)


class TestLinkedListDelete(unittest.TestCase):
    """删除操作测试"""

    def setUp(self):
        self.ll = LinkedList([1, 2, 3, 4, 5])

    def test_delete_head(self):
        result = self.ll.delete(1)
        self.assertEqual(result, 1)
        self.assertEqual(self.ll.to_list(), [2, 3, 4, 5])
        self.assertEqual(len(self.ll), 4)

    def test_delete_middle(self):
        result = self.ll.delete(3)
        self.assertEqual(result, 3)
        self.assertEqual(self.ll.to_list(), [1, 2, 4, 5])

    def test_delete_tail(self):
        result = self.ll.delete(5)
        self.assertEqual(result, 5)
        self.assertEqual(self.ll.to_list(), [1, 2, 3, 4])

    def test_delete_only_element(self):
        ll = LinkedList([42])
        result = ll.delete(42)
        self.assertEqual(result, 42)
        self.assertTrue(ll.is_empty())

    def test_delete_not_found(self):
        with self.assertRaises(ValueError):
            self.ll.delete(999)

    def test_delete_from_empty(self):
        ll = LinkedList()
        with self.assertRaises(ValueError):
            ll.delete(1)

    def test_delete_first_occurrence(self):
        ll = LinkedList([1, 2, 1, 3])
        ll.delete(1)
        self.assertEqual(ll.to_list(), [2, 1, 3])


class TestLinkedListDeleteHeadTail(unittest.TestCase):
    """删除头尾节点测试"""

    def test_delete_head(self):
        ll = LinkedList([1, 2, 3])
        result = ll.delete_head()
        self.assertEqual(result, 1)
        self.assertEqual(ll.to_list(), [2, 3])

    def test_delete_head_empty(self):
        ll = LinkedList()
        with self.assertRaises(IndexError):
            ll.delete_head()

    def test_delete_tail(self):
        ll = LinkedList([1, 2, 3])
        result = ll.delete_tail()
        self.assertEqual(result, 3)
        self.assertEqual(ll.to_list(), [1, 2])

    def test_delete_tail_single(self):
        ll = LinkedList([42])
        result = ll.delete_tail()
        self.assertEqual(result, 42)
        self.assertTrue(ll.is_empty())

    def test_delete_tail_empty(self):
        ll = LinkedList()
        with self.assertRaises(IndexError):
            ll.delete_tail()


class TestLinkedListClear(unittest.TestCase):
    """清空操作测试"""

    def test_clear_non_empty(self):
        ll = LinkedList([1, 2, 3])
        ll.clear()
        self.assertTrue(ll.is_empty())
        self.assertEqual(len(ll), 0)

    def test_clear_empty(self):
        ll = LinkedList()
        ll.clear()
        self.assertTrue(ll.is_empty())


class TestLinkedListSearch(unittest.TestCase):
    """查找操作测试"""

    def setUp(self):
        self.ll = LinkedList([10, 20, 30, 40])

    def test_search_found_head(self):
        node = self.ll.search(10)
        self.assertIsNotNone(node)
        self.assertEqual(node.data, 10)

    def test_search_found_middle(self):
        node = self.ll.search(30)
        self.assertEqual(node.data, 30)

    def test_search_not_found(self):
        self.assertIsNone(self.ll.search(999))

    def test_search_empty(self):
        ll = LinkedList()
        self.assertIsNone(ll.search(1))

    def test_contains(self):
        self.assertTrue(20 in self.ll)
        self.assertFalse(999 in self.ll)


class TestLinkedListIndexAccess(unittest.TestCase):
    """下标索引测试"""

    def setUp(self):
        self.ll = LinkedList([10, 20, 30, 40, 50])

    def test_getitem_positive(self):
        self.assertEqual(self.ll[0], 10)
        self.assertEqual(self.ll[2], 30)
        self.assertEqual(self.ll[4], 50)

    def test_getitem_negative(self):
        self.assertEqual(self.ll[-1], 50)
        self.assertEqual(self.ll[-3], 30)

    def test_getitem_out_of_range(self):
        with self.assertRaises(IndexError):
            _ = self.ll[10]
        with self.assertRaises(IndexError):
            _ = self.ll[-10]

    def test_setitem(self):
        self.ll[2] = 999
        self.assertEqual(self.ll[2], 999)
        self.assertEqual(self.ll.to_list(), [10, 20, 999, 40, 50])

    def test_setitem_negative(self):
        self.ll[-1] = 999
        self.assertEqual(self.ll.to_list(), [10, 20, 30, 40, 999])


class TestLinkedListMiddle(unittest.TestCase):
    """中间节点测试"""

    def test_middle_odd_length(self):
        ll = LinkedList([1, 2, 3, 4, 5])
        self.assertEqual(ll.get_middle(), 3)

    def test_middle_even_length(self):
        ll = LinkedList([1, 2, 3, 4])
        self.assertEqual(ll.get_middle(), 2)

    def test_middle_single(self):
        ll = LinkedList([42])
        self.assertEqual(ll.get_middle(), 42)

    def test_middle_empty(self):
        ll = LinkedList()
        with self.assertRaises(IndexError):
            ll.get_middle()


class TestLinkedListNthFromEnd(unittest.TestCase):
    """倒数第 n 个节点测试"""

    def setUp(self):
        self.ll = LinkedList([10, 20, 30, 40, 50])

    def test_nth_from_end_1(self):
        self.assertEqual(self.ll.get_nth_from_end(1), 50)

    def test_nth_from_end_3(self):
        self.assertEqual(self.ll.get_nth_from_end(3), 30)

    def test_nth_from_end_5(self):
        self.assertEqual(self.ll.get_nth_from_end(5), 10)

    def test_nth_from_end_invalid(self):
        with self.assertRaises(IndexError):
            self.ll.get_nth_from_end(0)
        with self.assertRaises(IndexError):
            self.ll.get_nth_from_end(6)
        with self.assertRaises(IndexError):
            self.ll.get_nth_from_end(-1)


class TestLinkedListReverse(unittest.TestCase):
    """反转操作测试"""

    def test_reverse_multiple(self):
        ll = LinkedList([1, 2, 3, 4, 5])
        ll.reverse()
        self.assertEqual(ll.to_list(), [5, 4, 3, 2, 1])

    def test_reverse_single(self):
        ll = LinkedList([42])
        ll.reverse()
        self.assertEqual(ll.to_list(), [42])

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        self.assertTrue(ll.is_empty())

    def test_reverse_chaining(self):
        ll = LinkedList([1, 2])
        result = ll.reverse()
        self.assertIs(result, ll)


class TestLinkedListCycle(unittest.TestCase):
    """环检测测试"""

    def test_no_cycle(self):
        ll = LinkedList([1, 2, 3])
        self.assertFalse(ll.has_cycle())

    def test_empty_no_cycle(self):
        ll = LinkedList()
        self.assertFalse(ll.has_cycle())

    def test_single_no_cycle(self):
        ll = LinkedList([42])
        self.assertFalse(ll.has_cycle())

    def test_has_cycle(self):
        # 手动创建有环链表
        node1 = Node(1)
        node2 = Node(2)
        node3 = Node(3)
        node1.next = node2
        node2.next = node3
        node3.next = node1  # 成环

        ll = LinkedList()
        ll._head = node1
        # 注意：有环时 size 不准确，但 has_cycle 不依赖 size
        self.assertTrue(ll.has_cycle())


class TestLinkedListRemoveDuplicates(unittest.TestCase):
    """去重测试"""

    def test_no_duplicates(self):
        ll = LinkedList([1, 2, 3])
        ll.remove_duplicates()
        self.assertEqual(ll.to_list(), [1, 2, 3])

    def test_consecutive_duplicates(self):
        ll = LinkedList([1, 1, 2, 2, 3])
        ll.remove_duplicates()
        self.assertEqual(ll.to_list(), [1, 2, 3])

    def test_non_consecutive_duplicates(self):
        ll = LinkedList([1, 2, 1, 3, 2])
        ll.remove_duplicates()
        self.assertEqual(ll.to_list(), [1, 2, 3])

    def test_all_duplicates(self):
        ll = LinkedList([5, 5, 5])
        ll.remove_duplicates()
        self.assertEqual(ll.to_list(), [5])

    def test_empty_and_single(self):
        LinkedList().remove_duplicates()
        ll = LinkedList([42])
        ll.remove_duplicates()
        self.assertEqual(ll.to_list(), [42])


class TestLinkedListMergeSorted(unittest.TestCase):
    """合并有序链表测试"""

    def test_both_non_empty(self):
        ll1 = LinkedList([1, 3, 5])
        ll2 = LinkedList([2, 4, 6])
        ll1.merge_sorted(ll2)
        self.assertEqual(ll1.to_list(), [1, 2, 3, 4, 5, 6])

    def test_with_duplicates(self):
        ll1 = LinkedList([1, 2, 4])
        ll2 = LinkedList([2, 3, 5])
        ll1.merge_sorted(ll2)
        self.assertEqual(ll1.to_list(), [1, 2, 2, 3, 4, 5])

    def test_one_empty(self):
        ll1 = LinkedList([1, 2])
        ll2 = LinkedList()
        ll1.merge_sorted(ll2)
        self.assertEqual(ll1.to_list(), [1, 2])

    def test_both_empty(self):
        ll1 = LinkedList()
        ll2 = LinkedList()
        ll1.merge_sorted(ll2)
        self.assertTrue(ll1.is_empty())

    def test_one_longer(self):
        ll1 = LinkedList([1])
        ll2 = LinkedList([2, 3, 4, 5])
        ll1.merge_sorted(ll2)
        self.assertEqual(ll1.to_list(), [1, 2, 3, 4, 5])


class TestLinkedListConcat(unittest.TestCase):
    """链表连接测试"""

    def test_add_two_non_empty(self):
        ll1 = LinkedList([1, 2])
        ll2 = LinkedList([3, 4])
        ll3 = ll1 + ll2
        self.assertEqual(ll3.to_list(), [1, 2, 3, 4])
        # 原链表不受影响
        self.assertEqual(ll1.to_list(), [1, 2])
        self.assertEqual(ll2.to_list(), [3, 4])

    def test_add_with_empty(self):
        ll1 = LinkedList([1])
        ll2 = LinkedList()
        ll3 = ll1 + ll2
        self.assertEqual(ll3.to_list(), [1])


class TestLinkedListIteration(unittest.TestCase):
    """迭代器测试"""

    def test_iteration(self):
        ll = LinkedList([1, 2, 3])
        result = [x for x in ll]
        self.assertEqual(result, [1, 2, 3])

    def test_iteration_empty(self):
        ll = LinkedList()
        result = list(ll)
        self.assertEqual(result, [])

    def test_bool(self):
        self.assertTrue(LinkedList([1]))
        self.assertFalse(LinkedList())


class TestLinkedListString(unittest.TestCase):
    """字符串表示测试"""

    def test_str_non_empty(self):
        ll = LinkedList([1, 2, 3])
        self.assertEqual(str(ll), "1 → 2 → 3 → None")

    def test_str_empty(self):
        ll = LinkedList()
        self.assertEqual(str(ll), "空链表")

    def test_repr(self):
        ll = LinkedList([1, 2])
        self.assertEqual(repr(ll), "LinkedList([1, 2])")


class TestLinkedListEdgeCases(unittest.TestCase):
    """边界情况测试"""

    def test_large_list(self):
        ll = LinkedList(range(1000))
        self.assertEqual(len(ll), 1000)
        self.assertEqual(ll[0], 0)
        self.assertEqual(ll[-1], 999)
        self.assertEqual(ll.get_middle(), 499)
        ll.reverse()
        self.assertEqual(ll[0], 999)
        self.assertEqual(ll[-1], 0)

    def test_mixed_types(self):
        ll = LinkedList([1, "a", 3.14, None])
        self.assertEqual(ll[0], 1)
        self.assertEqual(ll[1], "a")
        self.assertEqual(ll[2], 3.14)
        self.assertIsNone(ll[3])

    def test_dunder_bool(self):
        self.assertFalse(bool(LinkedList()))
        self.assertTrue(bool(LinkedList([1])))


if __name__ == "__main__":
    unittest.main()
