// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class SubmitKanjianRecordResponseBody extends TeaModel {
    @NameInMap("result")
    public SubmitKanjianRecordResponseBodyResult result;

    public static SubmitKanjianRecordResponseBody build(java.util.Map<String, ?> map) throws Exception {
        SubmitKanjianRecordResponseBody self = new SubmitKanjianRecordResponseBody();
        return TeaModel.build(map, self);
    }

    public SubmitKanjianRecordResponseBody setResult(SubmitKanjianRecordResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public SubmitKanjianRecordResponseBodyResult getResult() {
        return this.result;
    }

    public static class SubmitKanjianRecordResponseBodyResult extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>clip-001</p>
         */
        @NameInMap("bizId")
        public String bizId;

        /**
         * <strong>example:</strong>
         * <p>exec0002</p>
         */
        @NameInMap("executionId")
        public String executionId;

        /**
         * <strong>example:</strong>
         * <p>URL_EXPIRED</p>
         */
        @NameInMap("reason")
        public String reason;

        /**
         * <strong>example:</strong>
         * <p>record0001</p>
         */
        @NameInMap("recordId")
        public String recordId;

        /**
         * <strong>example:</strong>
         * <p>uploading</p>
         */
        @NameInMap("status")
        public String status;

        /**
         * <strong>example:</strong>
         * <p>2</p>
         */
        @NameInMap("versionNo")
        public String versionNo;

        public static SubmitKanjianRecordResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            SubmitKanjianRecordResponseBodyResult self = new SubmitKanjianRecordResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public SubmitKanjianRecordResponseBodyResult setBizId(String bizId) {
            this.bizId = bizId;
            return this;
        }
        public String getBizId() {
            return this.bizId;
        }

        public SubmitKanjianRecordResponseBodyResult setExecutionId(String executionId) {
            this.executionId = executionId;
            return this;
        }
        public String getExecutionId() {
            return this.executionId;
        }

        public SubmitKanjianRecordResponseBodyResult setReason(String reason) {
            this.reason = reason;
            return this;
        }
        public String getReason() {
            return this.reason;
        }

        public SubmitKanjianRecordResponseBodyResult setRecordId(String recordId) {
            this.recordId = recordId;
            return this;
        }
        public String getRecordId() {
            return this.recordId;
        }

        public SubmitKanjianRecordResponseBodyResult setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

        public SubmitKanjianRecordResponseBodyResult setVersionNo(String versionNo) {
            this.versionNo = versionNo;
            return this;
        }
        public String getVersionNo() {
            return this.versionNo;
        }

    }

}
