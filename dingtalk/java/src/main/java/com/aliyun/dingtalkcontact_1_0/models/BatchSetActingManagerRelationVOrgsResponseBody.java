// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchSetActingManagerRelationVOrgsResponseBody extends TeaModel {
    @NameInMap("data")
    public java.util.List<BatchSetActingManagerRelationVOrgsResponseBodyData> data;

    @NameInMap("result")
    public Boolean result;

    public static BatchSetActingManagerRelationVOrgsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchSetActingManagerRelationVOrgsResponseBody self = new BatchSetActingManagerRelationVOrgsResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchSetActingManagerRelationVOrgsResponseBody setData(java.util.List<BatchSetActingManagerRelationVOrgsResponseBodyData> data) {
        this.data = data;
        return this;
    }
    public java.util.List<BatchSetActingManagerRelationVOrgsResponseBodyData> getData() {
        return this.data;
    }

    public BatchSetActingManagerRelationVOrgsResponseBody setResult(Boolean result) {
        this.result = result;
        return this;
    }
    public Boolean getResult() {
        return this.result;
    }

    public static class BatchSetActingManagerRelationVOrgsResponseBodyData extends TeaModel {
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

        public static BatchSetActingManagerRelationVOrgsResponseBodyData build(java.util.Map<String, ?> map) throws Exception {
            BatchSetActingManagerRelationVOrgsResponseBodyData self = new BatchSetActingManagerRelationVOrgsResponseBodyData();
            return TeaModel.build(map, self);
        }

        public BatchSetActingManagerRelationVOrgsResponseBodyData setErrorCode(String errorCode) {
            this.errorCode = errorCode;
            return this;
        }
        public String getErrorCode() {
            return this.errorCode;
        }

        public BatchSetActingManagerRelationVOrgsResponseBodyData setErrorMsg(String errorMsg) {
            this.errorMsg = errorMsg;
            return this;
        }
        public String getErrorMsg() {
            return this.errorMsg;
        }

        public BatchSetActingManagerRelationVOrgsResponseBodyData setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchSetActingManagerRelationVOrgsResponseBodyData setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

        public BatchSetActingManagerRelationVOrgsResponseBodyData setToStaffId(String toStaffId) {
            this.toStaffId = toStaffId;
            return this;
        }
        public String getToStaffId() {
            return this.toStaffId;
        }

    }

}
