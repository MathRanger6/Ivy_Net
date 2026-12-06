#!/usr/bin/env bash
# B1–B3 plot campaign: full HERO grid + optional BDP / Act II / legacy single HERO + mosaic.
# Run from 520 root (Network_1P_shell/).
#
# Prerequisites:
#   - Feathers built with pipeline_config_b13_plots (or div_name + include_z_cols True on 11).
#   - Default HERO input: /home/user/data/active_pipeline/df_pipeline_11_cox_analysis.feather
#     (must include z_pool_mean_*, z_pool_loo_*, z_pool_minus_loo_* — re-run Cell 11 after b13 config).
#   - Fallback if 11 is narrow: active_pipeline/df_pipeline_10_5_cox_zscored.feather
#
# Usage:
#   bash talent/re_entry/run_army_b13_plot_campaign.sh
#   bash talent/re_entry/run_army_b13_plot_campaign.sh --quick          # smoke (3 HERO PNGs)
#   bash talent/re_entry/run_army_b13_plot_campaign.sh --hero-only    # skip BDP / mosaic
#   bash talent/re_entry/run_army_b13_plot_campaign.sh --input path/to.feather
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ -f "./sports/scripts/build_data_story_mosaic.py" ]]; then
  REPO="$(pwd)"
elif [[ -f "$SCRIPT_DIR/../../sports/scripts/build_data_story_mosaic.py" ]]; then
  REPO="$(cd "$SCRIPT_DIR/../.." && pwd)"
else
  echo "ERROR: Run from 520 root (folder with sports/ and talent/re_entry/)." >&2
  exit 1
fi
cd "$REPO"

HERO_ONLY=false
QUICK=false
INPUT_ARGS=()
TAG="${HERO_TAG:-b13_run1}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --hero-only)
      HERO_ONLY=true
      shift
      ;;
    --quick)
      QUICK=true
      shift
      ;;
    --input)
      INPUT_ARGS=(--input "$2")
      shift 2
      ;;
    --tag)
      TAG="$2"
      shift 2
      ;;
    *)
      echo "Unknown arg: $1" >&2
      exit 1
      ;;
  esac
done

SCRATCH="/home/user/data/active_pipeline"
DEFAULT_11="$SCRATCH/df_pipeline_11_cox_analysis.feather"
DEFAULT_105="$SCRATCH/df_pipeline_10_5_cox_zscored.feather"

if [[ ${#INPUT_ARGS[@]} -eq 0 ]]; then
  if [[ -f "$DEFAULT_11" ]]; then
    INPUT_ARGS=(--input "$DEFAULT_11")
    echo "HERO input: $DEFAULT_11"
  elif [[ -f "$DEFAULT_105" ]]; then
    INPUT_ARGS=(--input "$DEFAULT_105")
    echo "HERO input (fallback 10.5): $DEFAULT_105"
  else
    echo "ERROR: No default feather in $SCRATCH. Pass --input /path/to.feather" >&2
    exit 1
  fi
fi

echo "== B1–B3 plot campaign =="
echo "Repo: $REPO"
echo "HERO tag: $TAG"
echo ""

GRID_ARGS=(--tag "$TAG" "${INPUT_ARGS[@]}")
if $QUICK; then
  GRID_ARGS+=(--quick)
fi

python "$SCRIPT_DIR/army_hero_grid_runner.py" "${GRID_ARGS[@]}"

if $HERO_ONLY; then
  echo ""
  echo "HERO-only done. PNGs: talent/re_entry/output/hero/"
  exit 0
fi

python "$SCRIPT_DIR/army_basic_plots.py" --all "${INPUT_ARGS[@]}"
python "$SCRIPT_DIR/army_act2_probes.py" --plot all_probes "${INPUT_ARGS[@]}"
python "$SCRIPT_DIR/army_hero_slide_plot.py" "${INPUT_ARGS[@]}"
python "$SCRIPT_DIR/build_army_data_story.py"

echo ""
echo "Done."
echo "  HERO grid: talent/re_entry/output/hero/"
echo "  Mosaic:    talent/re_entry/output/data_story/ARMY_DATA_STORY_run1_3x3.png"
echo ""
echo "Competing-risks PNGs from Cell 11 live under: ./cox/cox_plots/ (520 notebook)."
