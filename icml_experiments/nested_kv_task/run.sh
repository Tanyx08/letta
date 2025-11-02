for nest in 4 3 2 1
do
for model in "qwen3:32b"
do
    for seed in 0 1 2 3 4 5 6 7 8 9 10
    do
        for baseline in $model "memgpt"
        do
            python -m icml_experiments.nested_kv_task.nested_kv \
                --model $model \
                --task kv_nested \
                --baseline $baseline \
                --nesting_levels $nest \
                --seed $seed        
        done
    done
done
done
