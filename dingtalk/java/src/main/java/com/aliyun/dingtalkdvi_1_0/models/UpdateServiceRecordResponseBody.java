// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class UpdateServiceRecordResponseBody extends TeaModel {
    @NameInMap("result")
    public UpdateServiceRecordResponseBodyResult result;

    public static UpdateServiceRecordResponseBody build(java.util.Map<String, ?> map) throws Exception {
        UpdateServiceRecordResponseBody self = new UpdateServiceRecordResponseBody();
        return TeaModel.build(map, self);
    }

    public UpdateServiceRecordResponseBody setResult(UpdateServiceRecordResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public UpdateServiceRecordResponseBodyResult getResult() {
        return this.result;
    }

    public static class UpdateServiceRecordResponseBodyResult extends TeaModel {
        @NameInMap("recordId")
        public String recordId;

        public static UpdateServiceRecordResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            UpdateServiceRecordResponseBodyResult self = new UpdateServiceRecordResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public UpdateServiceRecordResponseBodyResult setRecordId(String recordId) {
            this.recordId = recordId;
            return this;
        }
        public String getRecordId() {
            return this.recordId;
        }

    }

}
