"""Bijection between low-tree slots and a binary shape with leaf counts.

A slot is None or (label, left, right). A plain binary shape is None or
(left, right). Internal edges are indexed by preorder of the child nodes.
"""
from bisect import bisect_left


def _read_block(tree):
    values = []

    def visit(node):
        if node is None:
            return None
        if not isinstance(node, tuple) or len(node) != 3 or type(node[0]) is not int:
            raise ValueError("a slot node must be an integer-labelled binary tree")
        label, left, right = node
        shape = visit(left), visit(right)
        values.append(label)
        return shape

    shape = visit(tree)
    if any(x <= y for x, y in zip(values, values[1:])):
        raise ValueError("postorder within a nonempty slot must be strictly decreasing")
    return shape, values


def _pack_blocks(blocks):
    if not blocks:
        return None
    shape, values = blocks[0]
    anchors = values[::-1]
    groups = [[] for _ in range(len(anchors) + 1)]
    previous = 0
    for block in blocks[1:]:
        labels = block[1]
        group = bisect_left(anchors, labels[-1])
        if group < previous or bisect_left(anchors, labels[0]) != group:
            raise ValueError("the postorder of the slots contains 231")
        groups[group].append(block)
        previous = group

    # Graft the gap subtrees into external leaves from left to right.
    children = (_pack_blocks(group) for group in groups)

    def graft(node, cut):
        if node is None:
            return next(children)
        left, right = node
        return cut, graft(left, False), graft(right, False)

    return graft(shape, True)


def pack_slots(slots):
    """Encode one or more slots. Labels may be any distinct integers."""
    try:
        slots = list(slots)
    except TypeError as exc:
        raise ValueError("slots must be an iterable of trees") from exc
    if not slots:
        raise ValueError("a group must contain at least one slot")
    blocks = [_read_block(tree) for tree in slots if tree is not None]
    if not blocks:
        return None, (len(slots) - 1,)
    labels = [value for _, values in blocks for value in values]
    if len(set(labels)) != len(labels):
        raise ValueError("the labels in the slots must be distinct")

    marks = []

    def strip_marks(tree):
        if tree is None:
            return None
        cut, left, right = tree
        marks.append(cut)
        return strip_marks(left), strip_marks(right)

    shape = strip_marks(_pack_blocks(blocks))
    # The root has no incoming edge. Stars record blank slots or cut edges.
    symbols = [tree is None for tree in slots] + marks[1:]
    counts = [0]
    for star in symbols:
        if star:
            counts[-1] += 1
        else:
            counts.append(0)
    return shape, tuple(counts)


def _label_postorder(shape, labels):
    if shape is None:
        return None
    left = _label_postorder(shape[0], labels)
    right = _label_postorder(shape[1], labels)
    return next(labels), left, right


def unpack_slots(shape, counts):
    """Decode a plain shape and leaf counts to trees with labels 1 through l."""
    try:
        counts = tuple(counts)
    except TypeError as exc:
        raise ValueError("counts must be an iterable of nonnegative integers") from exc
    if not counts or any(type(v) is not int or v < 0 for v in counts):
        raise ValueError("counts must contain nonnegative integers")
    k = 1 + sum(counts)
    if shape is None:
        if len(counts) != 1:
            raise ValueError("the empty tree has exactly one external leaf")
        return [None] * k

    symbols = []
    for i, count in enumerate(counts):
        if i:
            symbols.append(False)
        symbols.extend([True] * count)
    edges = iter(symbols[k:])

    blocks = []
    rank = 0

    def component(node, labels):
        nonlocal rank
        if node is None:
            return None
        if not isinstance(node, tuple) or len(node) != 2:
            raise ValueError("a binary shape must be None or a pair of shapes")
        cut = True if labels is None else next(edges, None)
        if cut is None:
            raise ValueError("the number of leaf counts does not match the shape")
        if cut:
            # Reserve this block in preorder. Its first inorder label may occur later.
            index = len(blocks)
            blocks.append(None)
            labels = []
        left = component(node[0], labels)
        rank += 1
        labels.append(rank)
        right = component(node[1], labels)
        if cut:
            blocks[index] = _label_postorder((left, right), reversed(labels))
            return None
        return left, right

    component(shape, None)
    if next(edges, None) is not None or len(counts) < 2:
        raise ValueError("the number of leaf counts does not match the shape")
    occupied = iter(blocks)
    return [None if star else next(occupied) for star in symbols[:k]]
