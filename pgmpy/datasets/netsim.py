from pgmpy.datasets._base import BaseDataset


class NetSimSim1(BaseDataset):
    """
    Simulation 1 of the NetSim benchmark: simulated BOLD fMRI time series for a 5-node network with a known ground
    truth. The data has 50 subjects with 200 timepoints each, concatenated along the rows.

    Examples
    --------
    >>> from pgmpy.datasets import load_dataset
    >>> dataset = load_dataset("netsim_sim1")
    >>> dataset.data.shape
    (10000, 5)

    References
    ----------
    - :footcite:t:`smith_2011`
    """

    _tags = {
        "name": "netsim_sim1",
        "n_variables": 5,
        "n_samples": 10000,
        "has_ground_truth": True,
        "has_expert_knowledge": False,
        "has_missing_data": False,
        "has_index_col": False,
        "is_simulated": True,
        "is_interventional": False,
        "is_discrete": False,
        "is_continuous": True,
        "is_mixed": False,
        "is_ordinal": False,
    }

    base_url = "simulated/netsim"

    data_url = "data/netsim.sim1.continuous.txt"
    ground_truth_url = "ground.truth/netsim.sim1.ground.truth.graph.txt"
    expert_knowledge_url = None

    categorical_variables = []
    ordinal_variables = dict()
