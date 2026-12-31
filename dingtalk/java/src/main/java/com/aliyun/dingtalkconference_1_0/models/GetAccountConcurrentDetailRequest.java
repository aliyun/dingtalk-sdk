// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountConcurrentDetailRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("business")
    public String business;

    @NameInMap("maxResults")
    public Integer maxResults;

    @NameInMap("nextToken")
    public String nextToken;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("statType")
    public String statType;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>20261201</p>
     */
    @NameInMap("time")
    public String time;

    public static GetAccountConcurrentDetailRequest build(java.util.Map<String, ?> map) throws Exception {
        GetAccountConcurrentDetailRequest self = new GetAccountConcurrentDetailRequest();
        return TeaModel.build(map, self);
    }

    public GetAccountConcurrentDetailRequest setBusiness(String business) {
        this.business = business;
        return this;
    }
    public String getBusiness() {
        return this.business;
    }

    public GetAccountConcurrentDetailRequest setMaxResults(Integer maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Integer getMaxResults() {
        return this.maxResults;
    }

    public GetAccountConcurrentDetailRequest setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public GetAccountConcurrentDetailRequest setStatType(String statType) {
        this.statType = statType;
        return this;
    }
    public String getStatType() {
        return this.statType;
    }

    public GetAccountConcurrentDetailRequest setTime(String time) {
        this.time = time;
        return this;
    }
    public String getTime() {
        return this.time;
    }

}
