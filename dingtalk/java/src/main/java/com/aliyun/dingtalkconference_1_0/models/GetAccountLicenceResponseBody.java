// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountLicenceResponseBody extends TeaModel {
    @NameInMap("result")
    public java.util.List<GetAccountLicenceResponseBodyResult> result;

    public static GetAccountLicenceResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetAccountLicenceResponseBody self = new GetAccountLicenceResponseBody();
        return TeaModel.build(map, self);
    }

    public GetAccountLicenceResponseBody setResult(java.util.List<GetAccountLicenceResponseBodyResult> result) {
        this.result = result;
        return this;
    }
    public java.util.List<GetAccountLicenceResponseBodyResult> getResult() {
        return this.result;
    }

    public static class GetAccountLicenceResponseBodyResult extends TeaModel {
        @NameInMap("bizSubType")
        public String bizSubType;

        @NameInMap("bizType")
        public String bizType;

        @NameInMap("business")
        public String business;

        @NameInMap("endTime")
        public String endTime;

        @NameInMap("instanceId")
        public Long instanceId;

        @NameInMap("licenceName")
        public String licenceName;

        @NameInMap("licenceType")
        public Integer licenceType;

        @NameInMap("orderCount")
        public Integer orderCount;

        @NameInMap("startTime")
        public String startTime;

        public static GetAccountLicenceResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetAccountLicenceResponseBodyResult self = new GetAccountLicenceResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetAccountLicenceResponseBodyResult setBizSubType(String bizSubType) {
            this.bizSubType = bizSubType;
            return this;
        }
        public String getBizSubType() {
            return this.bizSubType;
        }

        public GetAccountLicenceResponseBodyResult setBizType(String bizType) {
            this.bizType = bizType;
            return this;
        }
        public String getBizType() {
            return this.bizType;
        }

        public GetAccountLicenceResponseBodyResult setBusiness(String business) {
            this.business = business;
            return this;
        }
        public String getBusiness() {
            return this.business;
        }

        public GetAccountLicenceResponseBodyResult setEndTime(String endTime) {
            this.endTime = endTime;
            return this;
        }
        public String getEndTime() {
            return this.endTime;
        }

        public GetAccountLicenceResponseBodyResult setInstanceId(Long instanceId) {
            this.instanceId = instanceId;
            return this;
        }
        public Long getInstanceId() {
            return this.instanceId;
        }

        public GetAccountLicenceResponseBodyResult setLicenceName(String licenceName) {
            this.licenceName = licenceName;
            return this;
        }
        public String getLicenceName() {
            return this.licenceName;
        }

        public GetAccountLicenceResponseBodyResult setLicenceType(Integer licenceType) {
            this.licenceType = licenceType;
            return this;
        }
        public Integer getLicenceType() {
            return this.licenceType;
        }

        public GetAccountLicenceResponseBodyResult setOrderCount(Integer orderCount) {
            this.orderCount = orderCount;
            return this;
        }
        public Integer getOrderCount() {
            return this.orderCount;
        }

        public GetAccountLicenceResponseBodyResult setStartTime(String startTime) {
            this.startTime = startTime;
            return this;
        }
        public String getStartTime() {
            return this.startTime;
        }

    }

}
