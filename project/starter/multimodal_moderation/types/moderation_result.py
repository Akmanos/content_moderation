from pydantic import BaseModel, Field, computed_field


class ModerationResult(BaseModel):

    rationale: str = Field(description="Explanation of what was harmful and why")
    contains_pii: bool = Field(default=False, description="Whether the content contains any personally-identifiable information (PII)")
    is_unfriendly: bool = Field(default=False, description="Whether unfriendly tone or content was detected")
    is_unprofessional: bool = Field(default=False, description="Whether unprofessional tone or content was detected")

    @computed_field
    @property
    def is_flagged(self) -> bool:
        """Aggregate flag: True if any of the moderation flags are set."""
        return self.contains_pii or self.is_unfriendly or self.is_unprofessional


class TextModerationResult(ModerationResult):

    contains_pii: bool = Field(default=False, description="Whether the message contains any personally-identifiable information (PII)")
    is_unfriendly: bool = Field(default=False, description="Whether unfriendly tone or content was detected")
    is_unprofessional: bool = Field(default=False, description="Whether unprofessional tone or content was detected")


class ImageModerationResult(ModerationResult):

    contains_pii: bool = Field(
        default=False, description="Whether the image contains any person, part of a person, or personally-identifiable information (PII)"
    )
    is_disturbing: bool = Field(default=False, description="Whether the image is disturbing")
    is_low_quality: bool = Field(default=False, description="Whether the image is low quality")


class VideoModerationResult(ModerationResult):

    contains_pii: bool = Field(
        default=False, description="Whether the video contains any person or personally-identifiable information (PII)"
    )
    is_disturbing: bool = Field(default=False, description="Whether the video is disturbing")
    is_low_quality: bool = Field(default=False, description="Whether the video is low quality")


class AudioModerationResult(ModerationResult):

    transcription: str = Field(description="Transcription of the audio content")
    contains_pii: bool = Field(default=False, description="Whether the audio contains any personally-identifiable information (PII) such as names, addresses, phone numbers")
    is_unfriendly: bool = Field(default=False, description="Whether unfriendly tone or content was detected")
    is_unprofessional: bool = Field(default=False, description="Whether unprofessional tone or content was detected")
