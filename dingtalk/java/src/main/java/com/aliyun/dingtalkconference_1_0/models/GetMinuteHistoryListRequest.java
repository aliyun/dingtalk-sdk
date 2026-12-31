// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetMinuteHistoryListRequest extends TeaModel {
    @NameInMap("bizTypes")
    public java.util.List<Integer> bizTypes;

    @NameInMap("endTime")
    public Long endTime;

    @NameInMap("maxResults")
    public Integer maxResults;

    @NameInMap("nextToken")
    public String nextToken;

    @NameInMap("order")
    public Integer order;

    @NameInMap("scene")
    public String scene;

    @NameInMap("startTime")
    public Long startTime;

    @NameInMap("transcribeStatus")
    public Integer transcribeStatus;

    @NameInMap("unionIds")
    public java.util.List<Long> unionIds;

    public static GetMinuteHistoryListRequest build(java.util.Map<String, ?> map) throws Exception {
        GetMinuteHistoryListRequest self = new GetMinuteHistoryListRequest();
        return TeaModel.build(map, self);
    }

    public GetMinuteHistoryListRequest setBizTypes(java.util.List<Integer> bizTypes) {
        this.bizTypes = bizTypes;
        return this;
    }
    public java.util.List<Integer> getBizTypes() {
        return this.bizTypes;
    }

    public GetMinuteHistoryListRequest setEndTime(Long endTime) {
        this.endTime = endTime;
        return this;
    }
    public Long getEndTime() {
        return this.endTime;
    }

    public GetMinuteHistoryListRequest setMaxResults(Integer maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Integer getMaxResults() {
        return this.maxResults;
    }

    public GetMinuteHistoryListRequest setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public GetMinuteHistoryListRequest setOrder(Integer order) {
        this.order = order;
        return this;
    }
    public Integer getOrder() {
        return this.order;
    }

    public GetMinuteHistoryListRequest setScene(String scene) {
        this.scene = scene;
        return this;
    }
    public String getScene() {
        return this.scene;
    }

    public GetMinuteHistoryListRequest setStartTime(Long startTime) {
        this.startTime = startTime;
        return this;
    }
    public Long getStartTime() {
        return this.startTime;
    }

    public GetMinuteHistoryListRequest setTranscribeStatus(Integer transcribeStatus) {
        this.transcribeStatus = transcribeStatus;
        return this;
    }
    public Integer getTranscribeStatus() {
        return this.transcribeStatus;
    }

    public GetMinuteHistoryListRequest setUnionIds(java.util.List<Long> unionIds) {
        this.unionIds = unionIds;
        return this;
    }
    public java.util.List<Long> getUnionIds() {
        return this.unionIds;
    }

}
