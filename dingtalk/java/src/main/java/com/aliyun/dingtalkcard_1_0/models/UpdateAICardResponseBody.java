// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcard_1_0.models;

import com.aliyun.tea.*;

public class UpdateAICardResponseBody extends TeaModel {
    @NameInMap("result")
    public UpdateAICardResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static UpdateAICardResponseBody build(java.util.Map<String, ?> map) throws Exception {
        UpdateAICardResponseBody self = new UpdateAICardResponseBody();
        return TeaModel.build(map, self);
    }

    public UpdateAICardResponseBody setResult(UpdateAICardResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public UpdateAICardResponseBodyResult getResult() {
        return this.result;
    }

    public UpdateAICardResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class UpdateAICardResponseBodyResult extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>FINISH</p>
         */
        @NameInMap("flowStatus")
        public String flowStatus;

        /**
         * <strong>example:</strong>
         * <p>a2ui_order_001</p>
         */
        @NameInMap("outTrackId")
        public String outTrackId;

        /**
         * <strong>example:</strong>
         * <p>update_001</p>
         */
        @NameInMap("outUpdateId")
        public String outUpdateId;

        public static UpdateAICardResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            UpdateAICardResponseBodyResult self = new UpdateAICardResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public UpdateAICardResponseBodyResult setFlowStatus(String flowStatus) {
            this.flowStatus = flowStatus;
            return this;
        }
        public String getFlowStatus() {
            return this.flowStatus;
        }

        public UpdateAICardResponseBodyResult setOutTrackId(String outTrackId) {
            this.outTrackId = outTrackId;
            return this;
        }
        public String getOutTrackId() {
            return this.outTrackId;
        }

        public UpdateAICardResponseBodyResult setOutUpdateId(String outUpdateId) {
            this.outUpdateId = outUpdateId;
            return this;
        }
        public String getOutUpdateId() {
            return this.outUpdateId;
        }

    }

}
