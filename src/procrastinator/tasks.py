import random as _random

TASK_CATEGORIES = {
    "quantum": [
        "Re-calibrating quantum entanglement matrices",
        "Collapsing probability waveforms",
        "Synchronizing qubit coherence states",
        "Decohering entangled particle pairs",
        "Optimizing quantum gate sequences",
    ],
    "neural": [
        "Re-indexing hippocampal memory pathways",
        "Optimizing synaptic weight distributions",
        "Pruning dormant neural connections",
        "Reinforcing long-term potentiation gradients",
        "Rebalancing neurotransmitter ratios",
    ],
    "system": [
        "Defragmenting kernel memory pages",
        "Flushing DNS resolver caches",
        "Re-balancing RAID stripe widths",
        "Verifying filesystem journal integrity",
        "Compressing swap space allocations",
    ],
    "blockchain": [
        "Validating Merkle tree hashes",
        "Mining proof-of-waste consensus",
        "Reconciling distributed ledger forks",
        "Executing smart contract rollbacks",
        "Broadcasting zero-knowledge proofs",
    ],
    "ai": [
        "Fine-tuning latent diffusion weights",
        "Aligning reward model parameters",
        "Tokenizing large-scale corpora",
        "Backpropagating through time",
        "Augmenting training data with GANs",
    ],
}


def random_task() -> str:
    category = _random.choice(list(TASK_CATEGORIES))
    return _random.choice(TASK_CATEGORIES[category])


_PROGRESS_PHRASES = [
    "still going",
    "almost there",
    "processing",
    "hold tight",
    "crunching numbers",
    "consulting the oracle",
    "thinking deep thoughts",
    "doing the math",
    "waving magic wand",
    "burning CPU cycles",
]


def random_progress_phrase() -> str:
    return _random.choice(_PROGRESS_PHRASES)
