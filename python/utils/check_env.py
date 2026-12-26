import gymnasium as gym
from gymnasium.utils.env_checker import check_env

from python.envs.kafana_env import KafanaEnv

def main():
    env = KafanaEnv(use_godot=False)
    check_env(env.unwrapped, skip_render_check=True)
    print("ENV CHECK PASSED")
    env.close()

if __name__ == "__main__":
    main()