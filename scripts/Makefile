# Figure/table regeneration for grite-corpus.
#
#   make mining    # use the committed coordination log
#   make figures   # also plot the raw experiments if available
#   make raw GRITE=/path/to/grite   # run the seeded experiments
#   make clean

GRITE      ?= ../../grite
RAW        ?= _raw
FIGURES    ?= ../figures
PY         ?= python3

.PHONY: figures mining raw clean

raw:
	$(GRITE)/scripts/run_experiments.sh --out $(RAW)

mining: | $(FIGURES)
	$(PY) ../mine/run.py --log ../data/coordination-log.csv --out "$(FIGURES)"

figures: mining
	@if test -f "$(RAW)/coordination.csv"; then \
		$(PY) plot_coordination.py --raw "$(RAW)" --out "$(FIGURES)"; \
	else \
		echo "Skipping C1: clone grite and run make raw GRITE=/path/to/grite"; \
	fi
	@# C2 convergence is asserted by ../../grite property tests (cargo test -p libgrite-core
	@# --test prop_crdt); a plot is added once the multi-clone sweep lands.
	@# $(PY) plot_convergence.py --raw $(RAW) --out $(FIGURES)

$(FIGURES):
	mkdir -p $(FIGURES)

clean:
	rm -rf $(RAW)
