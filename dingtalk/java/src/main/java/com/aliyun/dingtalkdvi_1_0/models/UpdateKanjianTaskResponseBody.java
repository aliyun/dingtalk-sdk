// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class UpdateKanjianTaskResponseBody extends TeaModel {
    @NameInMap("result")
    public UpdateKanjianTaskResponseBodyResult result;

    public static UpdateKanjianTaskResponseBody build(java.util.Map<String, ?> map) throws Exception {
        UpdateKanjianTaskResponseBody self = new UpdateKanjianTaskResponseBody();
        return TeaModel.build(map, self);
    }

    public UpdateKanjianTaskResponseBody setResult(UpdateKanjianTaskResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public UpdateKanjianTaskResponseBodyResult getResult() {
        return this.result;
    }

    public static class UpdateKanjianTaskResponseBodyResult extends TeaModel {
        @NameInMap("success")
        public Boolean success;

        public static UpdateKanjianTaskResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            UpdateKanjianTaskResponseBodyResult self = new UpdateKanjianTaskResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public UpdateKanjianTaskResponseBodyResult setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

    }

}
