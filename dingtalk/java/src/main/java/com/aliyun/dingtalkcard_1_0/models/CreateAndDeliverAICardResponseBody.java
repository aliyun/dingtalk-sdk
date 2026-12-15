// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcard_1_0.models;

import com.aliyun.tea.*;

public class CreateAndDeliverAICardResponseBody extends TeaModel {
    @NameInMap("result")
    public CreateAndDeliverAICardResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static CreateAndDeliverAICardResponseBody build(java.util.Map<String, ?> map) throws Exception {
        CreateAndDeliverAICardResponseBody self = new CreateAndDeliverAICardResponseBody();
        return TeaModel.build(map, self);
    }

    public CreateAndDeliverAICardResponseBody setResult(CreateAndDeliverAICardResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public CreateAndDeliverAICardResponseBodyResult getResult() {
        return this.result;
    }

    public CreateAndDeliverAICardResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class CreateAndDeliverAICardResponseBodyResultDeliverResults extends TeaModel {
        @NameInMap("carrierId")
        public String carrierId;

        @NameInMap("errorMsg")
        public String errorMsg;

        @NameInMap("spaceId")
        public String spaceId;

        /**
         * <strong>example:</strong>
         * <p>IM_GROUP</p>
         */
        @NameInMap("spaceType")
        public String spaceType;

        @NameInMap("success")
        public Boolean success;

        public static CreateAndDeliverAICardResponseBodyResultDeliverResults build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardResponseBodyResultDeliverResults self = new CreateAndDeliverAICardResponseBodyResultDeliverResults();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardResponseBodyResultDeliverResults setCarrierId(String carrierId) {
            this.carrierId = carrierId;
            return this;
        }
        public String getCarrierId() {
            return this.carrierId;
        }

        public CreateAndDeliverAICardResponseBodyResultDeliverResults setErrorMsg(String errorMsg) {
            this.errorMsg = errorMsg;
            return this;
        }
        public String getErrorMsg() {
            return this.errorMsg;
        }

        public CreateAndDeliverAICardResponseBodyResultDeliverResults setSpaceId(String spaceId) {
            this.spaceId = spaceId;
            return this;
        }
        public String getSpaceId() {
            return this.spaceId;
        }

        public CreateAndDeliverAICardResponseBodyResultDeliverResults setSpaceType(String spaceType) {
            this.spaceType = spaceType;
            return this;
        }
        public String getSpaceType() {
            return this.spaceType;
        }

        public CreateAndDeliverAICardResponseBodyResultDeliverResults setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

    }

    public static class CreateAndDeliverAICardResponseBodyResult extends TeaModel {
        @NameInMap("deliverResults")
        public java.util.List<CreateAndDeliverAICardResponseBodyResultDeliverResults> deliverResults;

        /**
         * <strong>example:</strong>
         * <p>a2ui_order_001</p>
         */
        @NameInMap("outTrackId")
        public String outTrackId;

        public static CreateAndDeliverAICardResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardResponseBodyResult self = new CreateAndDeliverAICardResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardResponseBodyResult setDeliverResults(java.util.List<CreateAndDeliverAICardResponseBodyResultDeliverResults> deliverResults) {
            this.deliverResults = deliverResults;
            return this;
        }
        public java.util.List<CreateAndDeliverAICardResponseBodyResultDeliverResults> getDeliverResults() {
            return this.deliverResults;
        }

        public CreateAndDeliverAICardResponseBodyResult setOutTrackId(String outTrackId) {
            this.outTrackId = outTrackId;
            return this;
        }
        public String getOutTrackId() {
            return this.outTrackId;
        }

    }

}
