// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchAddActingManagerRelationsResponseBody extends TeaModel {
    @NameInMap("data")
    public java.util.List<BatchAddActingManagerRelationsResponseBodyData> data;

    @NameInMap("result")
    public Boolean result;

    public static BatchAddActingManagerRelationsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchAddActingManagerRelationsResponseBody self = new BatchAddActingManagerRelationsResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchAddActingManagerRelationsResponseBody setData(java.util.List<BatchAddActingManagerRelationsResponseBodyData> data) {
        this.data = data;
        return this;
    }
    public java.util.List<BatchAddActingManagerRelationsResponseBodyData> getData() {
        return this.data;
    }

    public BatchAddActingManagerRelationsResponseBody setResult(Boolean result) {
        this.result = result;
        return this;
    }
    public Boolean getResult() {
        return this.result;
    }

    public static class BatchAddActingManagerRelationsResponseBodyData extends TeaModel {
        @NameInMap("errorCode")
        public String errorCode;

        @NameInMap("errorMsg")
        public String errorMsg;

        @NameInMap("fromStaffId")
        public String fromStaffId;

        @NameInMap("success")
        public Boolean success;

        @NameInMap("toStaffId")
        public String toStaffId;

        public static BatchAddActingManagerRelationsResponseBodyData build(java.util.Map<String, ?> map) throws Exception {
            BatchAddActingManagerRelationsResponseBodyData self = new BatchAddActingManagerRelationsResponseBodyData();
            return TeaModel.build(map, self);
        }

        public BatchAddActingManagerRelationsResponseBodyData setErrorCode(String errorCode) {
            this.errorCode = errorCode;
            return this;
        }
        public String getErrorCode() {
            return this.errorCode;
        }

        public BatchAddActingManagerRelationsResponseBodyData setErrorMsg(String errorMsg) {
            this.errorMsg = errorMsg;
            return this;
        }
        public String getErrorMsg() {
            return this.errorMsg;
        }

        public BatchAddActingManagerRelationsResponseBodyData setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchAddActingManagerRelationsResponseBodyData setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

        public BatchAddActingManagerRelationsResponseBodyData setToStaffId(String toStaffId) {
            this.toStaffId = toStaffId;
            return this;
        }
        public String getToStaffId() {
            return this.toStaffId;
        }

    }

}
