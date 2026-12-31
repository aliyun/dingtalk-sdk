<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetResourceOverviewResponseBody;

use AlibabaCloud\Tea\Model;

class result extends Model
{
    /**
     * @var string
     */
    public $availableCount;

    /**
     * @var string
     */
    public $bizType;

    /**
     * @var string
     */
    public $bizTypeName;

    /**
     * @var string
     */
    public $business;

    /**
     * @var string
     */
    public $freeType;

    /**
     * @var string
     */
    public $name;

    /**
     * @var string
     */
    public $resourceType;

    /**
     * @var string
     */
    public $totalCount;

    /**
     * @var string
     */
    public $totalFragment;

    /**
     * @var string
     */
    public $updateType;

    /**
     * @var string
     */
    public $validCount;

    /**
     * @var string
     */
    public $validFragment;
    protected $_name = [
        'availableCount' => 'availableCount',
        'bizType' => 'bizType',
        'bizTypeName' => 'bizTypeName',
        'business' => 'business',
        'freeType' => 'freeType',
        'name' => 'name',
        'resourceType' => 'resourceType',
        'totalCount' => 'totalCount',
        'totalFragment' => 'totalFragment',
        'updateType' => 'updateType',
        'validCount' => 'validCount',
        'validFragment' => 'validFragment',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->availableCount) {
            $res['availableCount'] = $this->availableCount;
        }
        if (null !== $this->bizType) {
            $res['bizType'] = $this->bizType;
        }
        if (null !== $this->bizTypeName) {
            $res['bizTypeName'] = $this->bizTypeName;
        }
        if (null !== $this->business) {
            $res['business'] = $this->business;
        }
        if (null !== $this->freeType) {
            $res['freeType'] = $this->freeType;
        }
        if (null !== $this->name) {
            $res['name'] = $this->name;
        }
        if (null !== $this->resourceType) {
            $res['resourceType'] = $this->resourceType;
        }
        if (null !== $this->totalCount) {
            $res['totalCount'] = $this->totalCount;
        }
        if (null !== $this->totalFragment) {
            $res['totalFragment'] = $this->totalFragment;
        }
        if (null !== $this->updateType) {
            $res['updateType'] = $this->updateType;
        }
        if (null !== $this->validCount) {
            $res['validCount'] = $this->validCount;
        }
        if (null !== $this->validFragment) {
            $res['validFragment'] = $this->validFragment;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return result
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['availableCount'])) {
            $model->availableCount = $map['availableCount'];
        }
        if (isset($map['bizType'])) {
            $model->bizType = $map['bizType'];
        }
        if (isset($map['bizTypeName'])) {
            $model->bizTypeName = $map['bizTypeName'];
        }
        if (isset($map['business'])) {
            $model->business = $map['business'];
        }
        if (isset($map['freeType'])) {
            $model->freeType = $map['freeType'];
        }
        if (isset($map['name'])) {
            $model->name = $map['name'];
        }
        if (isset($map['resourceType'])) {
            $model->resourceType = $map['resourceType'];
        }
        if (isset($map['totalCount'])) {
            $model->totalCount = $map['totalCount'];
        }
        if (isset($map['totalFragment'])) {
            $model->totalFragment = $map['totalFragment'];
        }
        if (isset($map['updateType'])) {
            $model->updateType = $map['updateType'];
        }
        if (isset($map['validCount'])) {
            $model->validCount = $map['validCount'];
        }
        if (isset($map['validFragment'])) {
            $model->validFragment = $map['validFragment'];
        }

        return $model;
    }
}
