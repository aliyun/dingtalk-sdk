// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class BindKanjianRecordTaskResponseBody extends TeaModel {
    @NameInMap("result")
    public BindKanjianRecordTaskResponseBodyResult result;

    public static BindKanjianRecordTaskResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BindKanjianRecordTaskResponseBody self = new BindKanjianRecordTaskResponseBody();
        return TeaModel.build(map, self);
    }

    public BindKanjianRecordTaskResponseBody setResult(BindKanjianRecordTaskResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public BindKanjianRecordTaskResponseBodyResult getResult() {
        return this.result;
    }

    public static class BindKanjianRecordTaskResponseBodyResult extends TeaModel {
        @NameInMap("executionId")
        public String executionId;

        @NameInMap("success")
        public Boolean success;

        @NameInMap("versionNo")
        public String versionNo;

        public static BindKanjianRecordTaskResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            BindKanjianRecordTaskResponseBodyResult self = new BindKanjianRecordTaskResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public BindKanjianRecordTaskResponseBodyResult setExecutionId(String executionId) {
            this.executionId = executionId;
            return this;
        }
        public String getExecutionId() {
            return this.executionId;
        }

        public BindKanjianRecordTaskResponseBodyResult setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

        public BindKanjianRecordTaskResponseBodyResult setVersionNo(String versionNo) {
            this.versionNo = versionNo;
            return this;
        }
        public String getVersionNo() {
            return this.versionNo;
        }

    }

}
