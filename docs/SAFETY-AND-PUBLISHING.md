# Safety and publishing checklist

Kap Stories is intended to publish children's stories. Treat child safety and quality review as release requirements.

## Before production
- Define the intended age range, language, tone, and educational/entertainment purpose.
- Use original characters, stories, artwork, and music, or assets with documented commercial rights.
- Do not use copyrighted characters or unlicensed music/artwork.

## Before approval
- Review dialogue, visuals, sound effects, thumbnails, titles, descriptions, and captions.
- Reject frightening, violent, sexual, discriminatory, dangerous, manipulative, or age-inappropriate material.
- Check educational claims for accuracy.
- Ensure there are no private details about real children.
- Confirm music, images, voices, and other assets have suitable usage rights.
- Require a human reviewer to approve the final rendered video.

## YouTube publishing
- Set the audience accurately. Content directed to children must be designated Made for Kids in accordance with YouTube requirements.
- Assess the actual audience and content; animation alone does not automatically make a video Made for Kids.
- Review current YouTube child-safety, child-directed content, monetization, and quality policies.
- Keep automatic publishing disabled until the complete review and compliance process has been tested.

## Reliability
- Make workflow steps idempotent so retries do not create duplicate uploads.
- Track render and upload status.
- Retry transient failures with bounded backoff and alert a human after repeated failures.
- Maintain a publishing buffer; no automation can guarantee zero delays.
