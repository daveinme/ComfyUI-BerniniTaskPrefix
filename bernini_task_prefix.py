TASK_PROMPTS = {
    "rv2v — video editing with reference":  "You are a helpful assistant specialized in video editing with reference.",
    "v2v  — video editing":                 "You are a helpful assistant specialized in video editing.",
    "t2v  — text to video":                 "You are a helpful assistant specialized in text-to-video generation.",
    "t2i  — text to image":                 "You are a helpful assistant specialized in text-to-image generation.",
    "r2v  — subject to video":              "You are a helpful assistant specialized in subject-to-video generation.",
    "r2i  — subject to image":              "You are a helpful assistant specialized in subject-to-image generation.",
    "i2v  — image to video":               "You are a helpful assistant specialized in image-to-video generation.",
    "i2i  — image editing":                "You are a helpful assistant specialized in image editing.",
    "default — generic":                   "You are a helpful assistant.",
}

_TASK_KEYS = list(TASK_PROMPTS.keys())


class BerniniTaskPrefix:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "task_type": (_TASK_KEYS, {"default": _TASK_KEYS[0]}),
                "user_prompt": ("STRING", {"multiline": True, "default": ""}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("full_prompt", "system_prompt")
    FUNCTION = "build"
    CATEGORY = "Bernini"

    def build(self, task_type, user_prompt):
        system = TASK_PROMPTS[task_type]
        user = user_prompt.strip()
        full = f"{system} {user}" if user else system
        return (full, system)


NODE_CLASS_MAPPINGS = {"BerniniTaskPrefix": BerniniTaskPrefix}
NODE_DISPLAY_NAME_MAPPINGS = {"BerniniTaskPrefix": "Bernini · Task Prefix"}
