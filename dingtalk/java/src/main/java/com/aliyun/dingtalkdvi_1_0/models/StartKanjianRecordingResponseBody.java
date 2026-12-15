// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class StartKanjianRecordingResponseBody extends TeaModel {
    @NameInMap("result")
    public StartKanjianRecordingResponseBodyResult result;

    public static StartKanjianRecordingResponseBody build(java.util.Map<String, ?> map) throws Exception {
        StartKanjianRecordingResponseBody self = new StartKanjianRecordingResponseBody();
        return TeaModel.build(map, self);
    }

    public StartKanjianRecordingResponseBody setResult(StartKanjianRecordingResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public StartKanjianRecordingResponseBodyResult getResult() {
        return this.result;
    }

    public static class StartKanjianRecordingResponseBodyResult extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>record0001</p>
         */
        @NameInMap("recordId")
        public String recordId;

        /**
         * <strong>example:</strong>
         * <p>session0001</p>
         */
        @NameInMap("sessionId")
        public String sessionId;

        public static StartKanjianRecordingResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            StartKanjianRecordingResponseBodyResult self = new StartKanjianRecordingResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public StartKanjianRecordingResponseBodyResult setRecordId(String recordId) {
            this.recordId = recordId;
            return this;
        }
        public String getRecordId() {
            return this.recordId;
        }

        public StartKanjianRecordingResponseBodyResult setSessionId(String sessionId) {
            this.sessionId = sessionId;
            return this;
        }
        public String getSessionId() {
            return this.sessionId;
        }

    }

}
