"""
链表工具类

提供单向链表的基本操作：创建、插入、删除、查找、反转、检测环等。
"""


class Node:
    """链表节点类"""

    def __init__(self, data):
        self.data = data
        self.next = None

    def __repr__(self):
        return f"Node({self.data})"


class LinkedList:
    """单向链表类"""

    def __init__(self, data=None):
        """
        初始化链表

        参数:
        data (list, optional): 可传入列表快速构建链表
        """
        self._head = None
        self._size = 0

        if data is not None:
            for item in data:
                self.append(item)

    # ──────────────── 基本属性 ────────────────

    @property
    def head(self):
        """返回头节点"""
        return self._head

    def is_empty(self):
        """判断链表是否为空"""
        return self._head is None

    def __len__(self):
        """返回链表长度"""
        return self._size

    def __bool__(self):
        return not self.is_empty()

    # ──────────────── 插入操作 ────────────────

    def append(self, data):
        """
        在链表末尾添加节点

        参数:
        data: 节点数据

        返回:
        Node: 新添加的节点
        """
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1
        return new_node

    def prepend(self, data):
        """
        在链表头部插入节点

        参数:
        data: 节点数据

        返回:
        Node: 新添加的节点
        """
        new_node = Node(data)
        new_node.next = self._head
        self._head = new_node
        self._size += 1
        return new_node

    def insert_after(self, prev_data, data):
        """
        在指定值节点之后插入新节点（仅第一个匹配项）

        参数:
        prev_data: 目标节点的数据值
        data: 新节点数据

        返回:
        Node: 新添加的节点

        抛出:
        ValueError: 未找到目标节点时
        """
        current = self._head
        while current and current.data != prev_data:
            current = current.next
        if current is None:
            raise ValueError(f"未找到值为 {prev_data} 的节点")

        new_node = Node(data)
        new_node.next = current.next
        current.next = new_node
        self._size += 1
        return new_node

    # ──────────────── 删除操作 ────────────────

    def delete(self, data):
        """
        删除第一个匹配指定值的节点

        参数:
        data: 要删除的节点数据

        返回:
        data: 被删除节点的数据

        抛出:
        ValueError: 未找到目标节点时
        """
        if self._head is None:
            raise ValueError("链表为空，无法删除")

        # 删除头节点
        if self._head.data == data:
            removed_data = self._head.data
            self._head = self._head.next
            self._size -= 1
            return removed_data

        # 遍历查找
        current = self._head
        while current.next and current.next.data != data:
            current = current.next

        if current.next is None:
            raise ValueError(f"未找到值为 {data} 的节点")

        removed_data = current.next.data
        current.next = current.next.next
        self._size -= 1
        return removed_data

    def delete_head(self):
        """
        删除头节点

        返回:
        data: 被删除节点的数据

        抛出:
        IndexError: 链表为空时
        """
        if self._head is None:
            raise IndexError("链表为空，无法删除头节点")
        removed_data = self._head.data
        self._head = self._head.next
        self._size -= 1
        return removed_data

    def delete_tail(self):
        """
        删除尾节点

        返回:
        data: 被删除节点的数据

        抛出:
        IndexError: 链表为空时
        """
        if self._head is None:
            raise IndexError("链表为空，无法删除尾节点")

        if self._head.next is None:
            return self.delete_head()

        current = self._head
        while current.next.next:
            current = current.next

        removed_data = current.next.data
        current.next = None
        self._size -= 1
        return removed_data

    def clear(self):
        """清空链表"""
        self._head = None
        self._size = 0

    # ──────────────── 查找操作 ────────────────

    def search(self, data):
        """
        查找第一个匹配指定值的节点

        参数:
        data: 要查找的数据

        返回:
        Node or None: 找到的节点，未找到返回 None
        """
        current = self._head
        while current:
            if current.data == data:
                return current
            current = current.next
        return None

    def __contains__(self, data):
        """支持 in 运算符"""
        return self.search(data) is not None

    def __getitem__(self, index):
        """
        按下标索引获取节点数据（支持负索引）

        参数:
        index (int): 索引，从 0 开始

        返回:
        data: 节点的数据

        抛出:
        IndexError: 索引越界时
        """
        length = self._size
        if index < 0:
            index += length
        if index < 0 or index >= length:
            raise IndexError("链表索引越界")

        current = self._head
        for _ in range(index):
            current = current.next
        return current.data

    def __setitem__(self, index, data):
        """
        按下标修改节点数据（支持负索引）

        参数:
        index (int): 索引
        data: 新的数据值

        抛出:
        IndexError: 索引越界时
        """
        length = self._size
        if index < 0:
            index += length
        if index < 0 or index >= length:
            raise IndexError("链表索引越界")

        current = self._head
        for _ in range(index):
            current = current.next
        current.data = data

    def get_middle(self):
        """
        获取链表的中间节点（快慢指针法）

        返回:
        data: 中间节点的数据

        抛出:
        IndexError: 链表为空时
        """
        if self._head is None:
            raise IndexError("链表为空")

        slow = fast = self._head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow.data

    def get_nth_from_end(self, n):
        """
        获取倒数第 n 个节点的数据

        参数:
        n (int): 倒数第几个（1 表示倒数第一个）

        返回:
        data: 节点数据

        抛出:
        IndexError: n 超出范围时
        """
        if n <= 0 or n > self._size:
            raise IndexError(f"倒数第 {n} 个超出链表范围")

        fast = slow = self._head
        # 快指针先走 n 步
        for _ in range(n):
            fast = fast.next
        while fast:
            slow = slow.next
            fast = fast.next
        return slow.data

    # ──────────────── 转换操作 ────────────────

    def to_list(self):
        """将链表转换为 Python 列表"""
        result = []
        current = self._head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __repr__(self):
        return f"LinkedList({self.to_list()})"

    def __str__(self):
        values = self.to_list()
        if not values:
            return "空链表"
        return " → ".join(str(v) for v in values) + " → None"

    def __iter__(self):
        """支持迭代"""
        current = self._head
        while current:
            yield current.data
            current = current.next

    # ──────────────── 链表操作 ────────────────

    def reverse(self):
        """
        反转链表（原地操作）

        返回:
        LinkedList: 自身，支持链式调用
        """
        prev = None
        current = self._head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self._head = prev
        return self

    def has_cycle(self):
        """
        检测链表是否有环（快慢指针法）

        返回:
        bool: 是否有环
        """
        slow = fast = self._head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False

    def remove_duplicates(self):
        """
        删除链表中的重复元素（保留第一个）

        返回:
        LinkedList: 自身，支持链式调用
        """
        if self._head is None:
            return self

        seen = {self._head.data}
        current = self._head
        while current.next:
            if current.next.data in seen:
                current.next = current.next.next
                self._size -= 1
            else:
                seen.add(current.next.data)
                current = current.next
        return self

    def merge_sorted(self, other):
        """
        合并两个有序链表（原地操作，修改自身）

        参数:
        other (LinkedList): 另一个有序链表

        返回:
        LinkedList: 自身，支持链式调用
        """
        dummy = Node(0)
        tail = dummy
        p = self._head
        q = other._head

        while p and q:
            if p.data <= q.data:
                tail.next = p
                p = p.next
            else:
                tail.next = q
                q = q.next
            tail = tail.next

        tail.next = p if p else q

        # 统计合并后的节点数
        count = 0
        current = dummy.next
        while current:
            count += 1
            current = current.next

        self._head = dummy.next
        self._size = count
        return self

    def __add__(self, other):
        """
        连接两个链表（返回新链表）

        参数:
        other (LinkedList): 另一个链表

        返回:
        LinkedList: 新链表
        """
        new_list = LinkedList()
        for data in self:
            new_list.append(data)
        for data in other:
            new_list.append(data)
        return new_list


# 示例使用
if __name__ == "__main__":
    # 创建链表
    ll = LinkedList([1, 2, 3, 4, 5])
    print(f"原始链表: {ll}")
    print(f"长度: {len(ll)}")
    print(f"转列表: {ll.to_list()}")

    # 基本操作
    ll.append(6)
    ll.prepend(0)
    print(f"头尾插入: {ll}")

    ll.insert_after(3, 99)
    print(f"在 3 之后插入 99: {ll}")

    ll.delete(99)
    print(f"删除 99: {ll}")

    # 反转
    ll.reverse()
    print(f"反转后: {ll}")

    # 按索引访问
    print(f"索引 0: {ll[0]}，索引 -1: {ll[-1]}")

    # 中间节点
    ll.reverse()
    print(f"中间节点: {ll.get_middle()}")

    # 检测环
    print(f"是否有环: {ll.has_cycle()}")

    # 删除重复
    ll2 = LinkedList([1, 2, 2, 3, 3, 3, 4])
    ll2.remove_duplicates()
    print(f"去重后: {ll2}")
