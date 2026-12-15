// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class StopKanjianRecordingResponseBody extends TeaModel {
    @NameInMap("result")
    public StopKanjianRecordingResponseBodyResult result;

    public static StopKanjianRecordingResponseBody build(java.util.Map<String, ?> map) throws Exception {
        StopKanjianRecordingResponseBody self = new StopKanjianRecordingResponseBody();
        return TeaModel.build(map, self);
    }

    public StopKanjianRecordingResponseBody setResult(StopKanjianRecordingResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public StopKanjianRecordingResponseBodyResult getResult() {
        return this.result;
    }

    public static class StopKanjianRecordingResponseBodyResult extends TeaModel {
        @NameInMap("success")
        public Boolean success;

        public static StopKanjianRecordingResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            StopKanjianRecordingResponseBodyResult self = new StopKanjianRecordingResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public StopKanjianRecordingResponseBodyResult setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

    }

}
