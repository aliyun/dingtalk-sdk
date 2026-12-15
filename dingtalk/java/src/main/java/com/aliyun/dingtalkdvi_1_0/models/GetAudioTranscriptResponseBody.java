// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetAudioTranscriptResponseBody extends TeaModel {
    @NameInMap("result")
    public GetAudioTranscriptResponseBodyResult result;

    public static GetAudioTranscriptResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetAudioTranscriptResponseBody self = new GetAudioTranscriptResponseBody();
        return TeaModel.build(map, self);
    }

    public GetAudioTranscriptResponseBody setResult(GetAudioTranscriptResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public GetAudioTranscriptResponseBodyResult getResult() {
        return this.result;
    }

    public static class GetAudioTranscriptResponseBodyResultSentences extends TeaModel {
        @NameInMap("channel")
        public String channel;

        @NameInMap("endTime")
        public Long endTime;

        @NameInMap("startTime")
        public Long startTime;

        @NameInMap("text")
        public String text;

        public static GetAudioTranscriptResponseBodyResultSentences build(java.util.Map<String, ?> map) throws Exception {
            GetAudioTranscriptResponseBodyResultSentences self = new GetAudioTranscriptResponseBodyResultSentences();
            return TeaModel.build(map, self);
        }

        public GetAudioTranscriptResponseBodyResultSentences setChannel(String channel) {
            this.channel = channel;
            return this;
        }
        public String getChannel() {
            return this.channel;
        }

        public GetAudioTranscriptResponseBodyResultSentences setEndTime(Long endTime) {
            this.endTime = endTime;
            return this;
        }
        public Long getEndTime() {
            return this.endTime;
        }

        public GetAudioTranscriptResponseBodyResultSentences setStartTime(Long startTime) {
            this.startTime = startTime;
            return this;
        }
        public Long getStartTime() {
            return this.startTime;
        }

        public GetAudioTranscriptResponseBodyResultSentences setText(String text) {
            this.text = text;
            return this;
        }
        public String getText() {
            return this.text;
        }

    }

    public static class GetAudioTranscriptResponseBodyResult extends TeaModel {
        @NameInMap("sentences")
        public java.util.List<GetAudioTranscriptResponseBodyResultSentences> sentences;

        @NameInMap("status")
        public String status;

        public static GetAudioTranscriptResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetAudioTranscriptResponseBodyResult self = new GetAudioTranscriptResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetAudioTranscriptResponseBodyResult setSentences(java.util.List<GetAudioTranscriptResponseBodyResultSentences> sentences) {
            this.sentences = sentences;
            return this;
        }
        public java.util.List<GetAudioTranscriptResponseBodyResultSentences> getSentences() {
            return this.sentences;
        }

        public GetAudioTranscriptResponseBodyResult setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

    }

}
