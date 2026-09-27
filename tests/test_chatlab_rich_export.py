import json
from extractor.exporter import build_chatlab_message, build_chatlab_header, _build_presentation


def test_rich_voice_keeps_transcription_and_archived_audio(tmp_path):
    (tmp_path / "voice.m4a").write_bytes(b"audio-fixture")
    payload = {"resource_url": {"url_list": ["https://expired.invalid/audio"]}, "duration": 3000}
    msg = {"msg_id": "srv_2", "msg_type": 0, "content": "", "sender_uid": "u", "sender_name": "Alice", "timestamp": 1700000000,
           "media_url": None, "media_local_path": "voice.m4a", "raw_data": json.dumps({"content_json": json.dumps(payload)}),
           "ref_msg": json.dumps({"server_id": "1", "nickname": "Bob", "content": "original [疑问]"}), "voice_transcription": "转写文字"}
    out, stats = build_chatlab_message(msg, None, str(tmp_path), users_map={}, owner_uid="u", owner_name="Alice", conv_type=1, conv_name="Bob", previous_shares={})
    assert out["content"] == "[语音 3秒] 转写文字"
    assert out["presentation"]["media"][0]["src"].startswith("data:audio/mp4;base64,")
    assert out["presentation"]["reply"] == {"author": "Bob", "content": "original [疑问]"}
    assert out["replyToMessageId"] == "srv_1"
    assert "message-presentation-v1" in build_chatlab_header("c", "Bob", 1, "u")["chatlab"]["extensions"]


def test_sticker_video_and_share_keep_viewer_resources(tmp_path):
    for kind, stats, filename in [("image", {"emoji": 1}, "sticker.gif"), ("video", {"video": 1}, "video.mp4")]:
        (tmp_path / filename).write_bytes(b"resource")
        result = _build_presentation({"media_local_path": filename}, {}, str(tmp_path), "label", 0, stats)
        assert result["media"][0]["kind"] == kind
        assert result["media"][0]["src"].startswith("data:")
    result = _build_presentation({}, {"itemId": "42", "content_title": "title", "content_name": "author", "content_thumb": {"url_list": ["https://cdn.example/cover.jpg"]}, "comment": "comment", "comment_user_name": "Bob"}, str(tmp_path), "[分享视频]", 24, {"share": 1})
    assert result["share"] == {"url": "https://www.douyin.com/video/42", "title": "title", "author": "author", "cover": "https://cdn.example/cover.jpg", "comment": "comment", "commentAuthor": "Bob"}


def test_archive_paths_do_not_escape_and_encrypted_images_are_not_rendered(tmp_path):
    media = tmp_path / "media"
    media.mkdir()
    secret = tmp_path / "outside.png"
    secret.write_bytes(b"outside archive")
    result = _build_presentation({"media_local_path": "../outside.png", "media_url": "https://cdn.example/encrypted"}, {"resource_url": {"skey": "key"}}, str(media), "[图片]", 1, {"image": 1})
    assert result["media"][0]["src"] == ""
