// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchDelActingManagerRelationsResponseBody extends TeaModel {
    @NameInMap("data")
    public java.util.List<BatchDelActingManagerRelationsResponseBodyData> data;

    @NameInMap("result")
    public Boolean result;

    public static BatchDelActingManagerRelationsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchDelActingManagerRelationsResponseBody self = new BatchDelActingManagerRelationsResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchDelActingManagerRelationsResponseBody setData(java.util.List<BatchDelActingManagerRelationsResponseBodyData> data) {
        this.data = data;
        return this;
    }
    public java.util.List<BatchDelActingManagerRelationsResponseBodyData> getData() {
        return this.data;
    }

    public BatchDelActingManagerRelationsResponseBody setResult(Boolean result) {
        this.result = result;
        return this;
    }
    public Boolean getResult() {
        return this.result;
    }

    public static class BatchDelActingManagerRelationsResponseBodyData extends TeaModel {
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

        public static BatchDelActingManagerRelationsResponseBodyData build(java.util.Map<String, ?> map) throws Exception {
            BatchDelActingManagerRelationsResponseBodyData self = new BatchDelActingManagerRelationsResponseBodyData();
            return TeaModel.build(map, self);
        }

        public BatchDelActingManagerRelationsResponseBodyData setErrorCode(String errorCode) {
            this.errorCode = errorCode;
            return this;
        }
        public String getErrorCode() {
            return this.errorCode;
        }

        public BatchDelActingManagerRelationsResponseBodyData setErrorMsg(String errorMsg) {
            this.errorMsg = errorMsg;
            return this;
        }
        public String getErrorMsg() {
            return this.errorMsg;
        }

        public BatchDelActingManagerRelationsResponseBodyData setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchDelActingManagerRelationsResponseBodyData setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

        public BatchDelActingManagerRelationsResponseBodyData setToStaffId(String toStaffId) {
            this.toStaffId = toStaffId;
            return this;
        }
        public String getToStaffId() {
            return this.toStaffId;
        }

    }

}
