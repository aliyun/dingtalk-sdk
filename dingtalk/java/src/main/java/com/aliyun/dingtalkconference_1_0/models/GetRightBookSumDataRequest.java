// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetRightBookSumDataRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("business")
    public String business;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>2026-12-21</p>
     */
    @NameInMap("endTime")
    public String endTime;

    @NameInMap("resourceType")
    public Integer resourceType;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>2026-12-01</p>
     */
    @NameInMap("startTime")
    public String startTime;

    public static GetRightBookSumDataRequest build(java.util.Map<String, ?> map) throws Exception {
        GetRightBookSumDataRequest self = new GetRightBookSumDataRequest();
        return TeaModel.build(map, self);
    }

    public GetRightBookSumDataRequest setBusiness(String business) {
        this.business = business;
        return this;
    }
    public String getBusiness() {
        return this.business;
    }

    public GetRightBookSumDataRequest setEndTime(String endTime) {
        this.endTime = endTime;
        return this;
    }
    public String getEndTime() {
        return this.endTime;
    }

    public GetRightBookSumDataRequest setResourceType(Integer resourceType) {
        this.resourceType = resourceType;
        return this;
    }
    public Integer getResourceType() {
        return this.resourceType;
    }

    public GetRightBookSumDataRequest setStartTime(String startTime) {
        this.startTime = startTime;
        return this;
    }
    public String getStartTime() {
        return this.startTime;
    }

}
