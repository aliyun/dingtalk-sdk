// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountGoodsConcurrentDataRequest extends TeaModel {
    @NameInMap("bizSubType")
    public String bizSubType;

    @NameInMap("bizType")
    public String bizType;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("business")
    public String business;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>2026-12-31</p>
     */
    @NameInMap("endTime")
    public String endTime;

    @NameInMap("resourceType")
    public String resourceType;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>2026-12-01</p>
     */
    @NameInMap("startTime")
    public String startTime;

    public static GetAccountGoodsConcurrentDataRequest build(java.util.Map<String, ?> map) throws Exception {
        GetAccountGoodsConcurrentDataRequest self = new GetAccountGoodsConcurrentDataRequest();
        return TeaModel.build(map, self);
    }

    public GetAccountGoodsConcurrentDataRequest setBizSubType(String bizSubType) {
        this.bizSubType = bizSubType;
        return this;
    }
    public String getBizSubType() {
        return this.bizSubType;
    }

    public GetAccountGoodsConcurrentDataRequest setBizType(String bizType) {
        this.bizType = bizType;
        return this;
    }
    public String getBizType() {
        return this.bizType;
    }

    public GetAccountGoodsConcurrentDataRequest setBusiness(String business) {
        this.business = business;
        return this;
    }
    public String getBusiness() {
        return this.business;
    }

    public GetAccountGoodsConcurrentDataRequest setEndTime(String endTime) {
        this.endTime = endTime;
        return this;
    }
    public String getEndTime() {
        return this.endTime;
    }

    public GetAccountGoodsConcurrentDataRequest setResourceType(String resourceType) {
        this.resourceType = resourceType;
        return this;
    }
    public String getResourceType() {
        return this.resourceType;
    }

    public GetAccountGoodsConcurrentDataRequest setStartTime(String startTime) {
        this.startTime = startTime;
        return this;
    }
    public String getStartTime() {
        return this.startTime;
    }

}
