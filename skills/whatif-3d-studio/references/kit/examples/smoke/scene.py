def build(W, T):
    W.yard(); W.hole("pit", ("box", (4, 3, 1.5)), loc=(0, 0, 0))
    return [W.view("wide", (0, 1.2, -0.5), 0, T.end)]
